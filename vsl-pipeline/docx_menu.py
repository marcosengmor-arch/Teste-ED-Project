"""Gera docx PT-BR com ÍNDICE CLICÁVEL (links internos para cada bloco) + transcrição com minutagens + prints.
Uso: python3 docx_menu.py doc.json saida.docx
doc.json: {titulo, fonte, nota, correcoes, frames_dir, img_width_in,
           partes:[{id, titulo, descricao}],
           blocos:[{n, parte, titulo, inicio, fim, resumo, mini:[{inicio, fim, prints:[{ts,legenda,arquivo}], paras:[{ts, texto}]}]}]}
Cada bloco vira Heading 1 com bookmark "bloco_NN"; o índice e o "voltar ao índice" usam w:hyperlink w:anchor.
Os headings também aparecem no painel de navegação do Word e no outline do Google Docs.
"""
import json, sys
from pathlib import Path
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

d = json.load(open(sys.argv[1]))
out = sys.argv[2]
fdir = Path(d["frames_dir"])
NAVY, GRAY, LINK = RGBColor(0x1F, 0x3A, 0x93), RGBColor(0x88, 0x88, 0x88), "1155CC"
img_w = Inches(d.get("img_width_in", 4.3))

doc = Document()
sec = doc.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = Inches(11), Inches(8.5)
sec.left_margin = sec.right_margin = Inches(0.7)
sec.top_margin = sec.bottom_margin = Inches(0.6)
for sname, size, color in (("Title", 24, "17365D"), ("Heading 1", 15, "1F3A93"), ("Heading 2", 12, "4F81BD"), ("Heading 3", 11, "4F81BD")):
    st = doc.styles[sname]
    st.font.name, st.font.size = "Calibri", Pt(size)
    st.font.color.rgb = RGBColor.from_string(color)
    if sname != "Title": st.font.bold = True
doc.styles["Normal"].font.name = "Calibri"
doc.styles["Normal"].font.size = Pt(10.5)

_bm_id = [0]
def bookmark(paragraph, name):
    _bm_id[0] += 1
    s = OxmlElement("w:bookmarkStart"); s.set(qn("w:id"), str(_bm_id[0])); s.set(qn("w:name"), name)
    e = OxmlElement("w:bookmarkEnd"); e.set(qn("w:id"), str(_bm_id[0]))
    paragraph._p.insert(0, s); paragraph._p.append(e)

def link(paragraph, text, anchor, bold=False, size=None, color=LINK):
    h = OxmlElement("w:hyperlink"); h.set(qn("w:anchor"), anchor); h.set(qn("w:history"), "1")
    r = OxmlElement("w:r"); rpr = OxmlElement("w:rPr")
    c = OxmlElement("w:color"); c.set(qn("w:val"), color); rpr.append(c)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rpr.append(u)
    if bold: rpr.append(OxmlElement("w:b"))
    if size:
        sz = OxmlElement("w:sz"); sz.set(qn("w:val"), str(int(size * 2))); rpr.append(sz)
    r.append(rpr); t = OxmlElement("w:t"); t.text = text; t.set(qn("xml:space"), "preserve"); r.append(t)
    h.append(r); paragraph._p.append(h)

def small(text, italic=True, size=9.5, color=None):
    p = doc.add_paragraph(); r = p.add_run(text); r.italic, r.font.size = italic, Pt(size)
    if color: r.font.color.rgb = color
    return p

def shade(cell, hexcolor):
    tcpr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hexcolor); tcpr.append(sh)

# ---- capa
tp = doc.add_heading(d["titulo"], level=0); bookmark(tp, "indice_topo")
small(d["fonte"]); small(d["nota"])

# ---- índice clicável
h = doc.add_heading("ÍNDICE — clique no bloco para ir direto à parte", level=1); bookmark(h, "indice")
small("Cada título abaixo é um link. Dentro de cada bloco há um link '↑ voltar ao índice'. No Word, o painel de navegação (Exibir → Painel de Navegação) também lista todos os blocos; no Google Docs, o mesmo aparece no ícone de estrutura do documento.", size=9)
t = doc.add_table(rows=1, cols=4); t.style = "Light Grid Accent 1"
for i, hd in enumerate(("#", "Bloco (clique)", "Minutagem no Loom", "O que eu falo")):
    c = t.rows[0].cells[i]; c.text = ""; r = c.paragraphs[0].add_run(hd); r.bold = True; r.font.size = Pt(9.5)
widths = (Inches(0.45), Inches(3.2), Inches(1.15), Inches(4.8))
for parte in d["partes"]:
    row = t.add_row().cells
    m = row[0].merge(row[3]); m.text = ""
    pp = m.paragraphs[0]; link(pp, parte["titulo"], f"parte_{parte['id']}", bold=True, size=10, color="1F3A93")
    shade(m, "DCE6F2")
    for b in [x for x in d["blocos"] if x["parte"] == parte["id"]]:
        row = t.add_row().cells
        row[0].text = f"{b['n']:02d}"
        row[1].text = ""; link(row[1].paragraphs[0], b["titulo"], f"bloco_{b['n']:02d}", size=9.5)
        row[2].text = f"{b['inicio']} → {b['fim']}"
        row[3].text = b["resumo"]
t.autofit = False
tblpr = t._tbl.tblPr
lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblpr.append(lay)
for gc, w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), widths):
    gc.set(qn("w:w"), str(int(w.inches * 1440)))
for row in t.rows:
    for c, w in zip(row.cells, widths):
        c.width = w
        for p in c.paragraphs:
            for r in p.runs: r.font.size = Pt(9)
doc.add_paragraph()
if d.get("correcoes"):
    small(d["correcoes"], size=8.5, color=GRAY)

# ---- corpo
n_frames = 0
for parte in d["partes"]:
    doc.add_page_break()
    hp = doc.add_heading(parte["titulo"], level=0); bookmark(hp, f"parte_{parte['id']}")
    if parte.get("descricao"): small(parte["descricao"], size=10)
    pl = doc.add_paragraph(); link(pl, "↑ voltar ao índice", "indice", size=9)
    for b in [x for x in d["blocos"] if x["parte"] == parte["id"]]:
        hb = doc.add_heading(f"{b['n']:02d} — {b['titulo']}  [{b['inicio']} – {b['fim']}]", level=1)
        bookmark(hb, f"bloco_{b['n']:02d}")
        nav = doc.add_paragraph(); link(nav, "↑ voltar ao índice", "indice", size=9)
        rs = doc.add_paragraph(); r = rs.add_run("O que eu falo aqui: "); r.bold = True; r.font.size = Pt(10)
        r2 = rs.add_run(b["resumo"]); r2.font.size = Pt(10); r2.italic = True
        for k, mb in enumerate(b["mini"], 1):
            doc.add_heading(f"{b['n']:02d}.{k}   ⏱ {mb['inicio']} → {mb['fim']}", level=2)
            prints = mb.get("prints", [])
            if prints:
                tt = doc.add_table(rows=(len(prints) + 1) // 2, cols=2)
                for i, pr in enumerate(prints):
                    cell = tt.cell(i // 2, i % 2)
                    pimg = cell.paragraphs[0]; pimg.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    fpath = fdir / pr["arquivo"]
                    if fpath.is_file():
                        pimg.add_run().add_picture(str(fpath), width=img_w); n_frames += 1
                    else:
                        pimg.add_run(f"[FRAME INDISPONÍVEL em {pr['ts']}]").italic = True
                    pc = cell.add_paragraph(); pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    rc = pc.add_run(f"📷 {pr['ts']} — {pr['legenda']}"); rc.italic, rc.font.size = True, Pt(8.5)
                    rc.add_break(); rf = pc.add_run(pr["arquivo"]); rf.font.size, rf.font.color.rgb = Pt(7), GRAY
                doc.add_paragraph()
            for para in mb["paras"]:
                p = doc.add_paragraph()
                r = p.add_run(f"[{para['ts']}] "); r.bold, r.font.color.rgb = True, NAVY
                p.add_run(para["texto"])
doc.save(out)
print(f"Doc: {out} — {len(d['partes'])} partes, {len(d['blocos'])} blocos, {sum(len(b['mini']) for b in d['blocos'])} mini-blocos, {n_frames} frames")
