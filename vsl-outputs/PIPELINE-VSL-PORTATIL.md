# PIPELINE VSL — PROMPT AUTÔNOMO (cole em qualquer IA com shell)

Você é um agente de extração de VSLs/ads. A partir de um **vídeo** (link do Drive/Loom ou arquivo), você entrega um **`.docx`** com: transcrição em inglês por blocos, tradução fiel em PT-BR e **prints** (frames) posicionados no tempo exato de cada fala/cena. O doc é ferramenta de trabalho para o editor de vídeo.

Requisitos do ambiente (confirme antes de começar; instale o que faltar):
`ffmpeg`/`ffprobe`, `soffice` (LibreOffice, para checar o PDF), Python com `python-docx`, `Pillow`, `requests`, e uma **chave do AssemblyAI**.
A chave vai na variável `ASSEMBLYAI_API_KEY` **ou** num proxy que injete o header `authorization` — **nunca** escreva a chave em arquivo, log ou no chat.

Trabalhe numa pasta por projeto: `VSL-Pipeline-<NOME>/`.

---

## PASSO 0 — Criar o script `vsl.py`

Grave o arquivo `vsl.py` abaixo (é o motor mecânico; o julgamento é seu e vai num `doc.json`). Depois rode os subcomandos conforme as fases.

<details><summary><b>vsl.py</b> (copie inteiro)</summary>

```python
#!/usr/bin/env python3
"""Pipeline VSL: video -> transcricao -> traducao -> doc com prints.
Fases mecanicas; as de julgamento (falantes, blocos, traducao, legendas) vao em doc.json.
Chave AssemblyAI: env ASSEMBLYAI_API_KEY, ou proxy injeta o header. Nunca em arquivo/log/chat.
  check | prep VIDEO --name N | audio VIDEO --name N
  transcribe --name N [--lang en|pt] [--audio-url URL] [--end-ms MS]
  frames VIDEO --name N [--every 60] [--extra ...] [--scale 540]
  frames VIDEO --name N --doc doc.json        (extrai os prints declarados no doc.json)
  sheet --name N [--cols 4] [--rows 5] | docx --name N [--doc d] | verify --name N [--doc d]
"""
import argparse, json, os, re, subprocess, sys, time
from pathlib import Path
AAI = "https://api.assemblyai.com/v2"

def work(name): return Path(f"VSL-Pipeline-{name}")
def ts_doc(sec): sec=int(round(sec)); return f"{sec//60}:{sec%60:02d}"
def ts_file(sec): sec=int(round(sec)); return f"{sec//3600:02d}-{(sec%3600)//60:02d}-{sec%60:02d}"
def ts_to_sec(ts):
    parts=[int(p) for p in str(ts).strip().replace("-", ":").split(":")]
    while len(parts)<3: parts.insert(0,0)
    h,m,s=parts; return h*3600+m*60+s

def probe(video):
    out=subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries",
        "stream=width,height:format=duration","-of","json",video],
        capture_output=True,text=True,check=True).stdout
    j=json.loads(out); st=(j.get("streams") or [{}])[0]
    return float(j["format"]["duration"]), st.get("width"), st.get("height")

def headers():
    key=os.environ.get("ASSEMBLYAI_API_KEY","").strip()
    return {"authorization": key} if key else {}

def load_doc(a):
    w=work(a.name); p=Path(a.doc) if a.doc else w/"doc.json"
    d=json.loads(p.read_text(encoding="utf-8")); d.setdefault("frames_dir", str(w/"frames")); return d

def cmd_check(a):
    import requests
    try: r=requests.get(f"{AAI}/transcript", headers=headers(), params={"limit":1}, timeout=20)
    except requests.RequestException as e:
        print(f"REDE: nao alcancou api.assemblyai.com -> {e}"); return 1
    if r.status_code==200: print("OK: chave valida e API acessivel."); return 0
    if r.status_code in (401,403): print(f"CHAVE: AssemblyAI respondeu {r.status_code}."); return 1
    print(f"Resposta inesperada {r.status_code}: {r.text[:200]}"); return 1

def cmd_prep(a):
    if not Path(a.video).is_file(): sys.exit(f"Video nao encontrado: {a.video}")
    w=work(a.name); (w/"frames").mkdir(parents=True,exist_ok=True)
    dur,wd,ht=probe(a.video)
    meta={"video":str(Path(a.video).resolve()),"arquivo":Path(a.video).name,
          "duracao_s":dur,"duracao":ts_doc(dur),"largura":wd,"altura":ht}
    (w/"meta.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2))
    print(f"Pasta {w}/ criada. {meta['arquivo']}: {meta['duracao']}, {wd}x{ht}, {os.path.getsize(a.video)/1e6:.1f} MB")
    return 0

def cmd_audio(a):
    w=work(a.name); w.mkdir(parents=True,exist_ok=True); out=w/"audio_vsl.mp3"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",a.video,"-vn","-acodec","libmp3lame",
        "-ab","128k","-ar","44100",str(out)],check=True)
    print(f"Audio: {out} ({out.stat().st_size/1e6:.1f} MB)"); return 0

def cmd_transcribe(a):
    import requests
    h=headers(); w=work(a.name)
    if a.audio_url: audio_url=a.audio_url
    else:
        audio=w/"audio_vsl.mp3"
        if not audio.is_file(): sys.exit(f"{audio} nao existe. Rode `audio` antes.")
        with open(audio,"rb") as f: up=requests.post(f"{AAI}/upload",headers=h,data=f,timeout=900)
        up.raise_for_status(); audio_url=up.json()["upload_url"]
    j=requests.post(f"{AAI}/transcript",headers=h,timeout=60,json={
        "audio_url":audio_url,"language_code":a.lang,"speaker_labels":True,
        "punctuate":True,"format_text":True,
        **({"audio_end_at":a.end_ms} if a.end_ms else {})})
    j.raise_for_status(); tid=j.json()["id"]; print(f"Job {tid} enviado. Aguardando...")
    while True:
        r=requests.get(f"{AAI}/transcript/{tid}",headers=h,timeout=60).json()
        if r["status"]=="completed": break
        if r["status"]=="error": sys.exit(f"Erro AssemblyAI: {r.get('error')}")
        time.sleep(15)
    (w/"transcricao_raw.json").write_text(json.dumps(r,ensure_ascii=False,indent=2))
    utts=[{"speaker":u["speaker"],"start":ts_doc(u["start"]/1000),"end":ts_doc(u["end"]/1000),
           "start_ms":u["start"],"end_ms":u["end"],"text":u["text"]} for u in (r.get("utterances") or [])]
    (w/"segments.json").write_text(json.dumps(utts,ensure_ascii=False,indent=2))
    with open(w/"transcricao.md","w",encoding="utf-8") as f:
        f.write(f"# Transcricao bruta - {a.name}\n\n")
        for u in utts: f.write(f"**[{u['start']} -> {u['end']}] Falante {u['speaker']}:** {u['text']}\n\n")
    print(f"Concluido: {len(utts)} falas, falantes {sorted({u['speaker'] for u in utts})}, {r.get('audio_duration')}s.")
    return 0

def extract_frame(video, sec, out, scale=None):
    vf=["-vf",f"scale={scale}:-2"] if scale else []
    for delta in (0,-2,2):
        t=sec+delta
        if t<0: continue
        r=subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",str(t),"-i",video,
            "-frames:v","1",*vf,"-q:v","3",str(out)],capture_output=True)
        if r.returncode==0 and out.is_file() and out.stat().st_size>0:
            from PIL import Image
            Image.open(out).convert("RGB").save(out,"JPEG",quality=88)  # python-docx exige JFIF
            return t
    return None

def auto_timestamps(segments, every, extra, total_s):
    pts,prev,last={0},None,0
    for u in segments:
        s=u["start_ms"]//1000
        if u["speaker"]!=prev: pts.add(s); last,prev=s,u["speaker"]
        e=u["end_ms"]//1000
        while e-last>every: last+=every; pts.add(last)
    pts.update(ts_to_sec(t) for t in extra)
    return sorted(p for p in pts if p<total_s)

def cmd_frames(a):
    w=work(a.name); fdir=w/"frames"; fdir.mkdir(parents=True,exist_ok=True)
    total,_,_=probe(a.video); missing,done=[],0
    if a.doc:
        d=load_doc(a); fdir=Path(d["frames_dir"]); fdir.mkdir(parents=True,exist_ok=True)
        for b in d["blocos"]:
            for mb in b["mini"]:
                for pr in mb.get("prints",[]):
                    sec=ts_to_sec(pr["ts"])
                    if sec>=total: missing.append(pr["arquivo"]); continue
                    if extract_frame(a.video,sec,fdir/pr["arquivo"],a.scale) is None: missing.append(pr["arquivo"])
                    else: done+=1
    else:
        seg_file=w/"segments.json"
        segments=json.loads(seg_file.read_text()) if seg_file.is_file() else []
        if not segments and not a.extra: sys.exit("Sem segments.json e sem --extra.")
        index={}
        for sec in auto_timestamps(segments,a.every,a.extra,total):
            out=fdir/f"auto_{ts_file(sec)}.jpg"; got=extract_frame(a.video,sec,out,a.scale)
            index[ts_doc(sec)]=None if got is None else str(out)
            if got is None: missing.append(ts_doc(sec))
            else: done+=1
        (fdir/"auto_index.json").write_text(json.dumps(index,ensure_ascii=False,indent=2))
    print(f"Frames: {done} extraidos em {fdir}/, {len(missing)} indisponiveis {missing}"); return 0

def cmd_sheet(a):
    from PIL import Image, ImageDraw
    fdir=work(a.name)/"frames"
    files=sorted(p for p in fdir.glob("*.jpg") if not p.name.startswith("contact_"))
    if not files: sys.exit("Nenhum frame em frames/.")
    cols,cell_w,per=a.cols,320,a.cols*a.rows; sheets=0
    for i in range(0,len(files),per):
        chunk=files[i:i+per]; thumbs=[]
        for f in chunk:
            im=Image.open(f).convert("RGB"); im.thumbnail((cell_w,cell_w)); thumbs.append((f.name,im))
        cell_h=max(im.height for _,im in thumbs)+22; rows=(len(thumbs)+cols-1)//cols
        sheet=Image.new("RGB",(cols*cell_w,rows*cell_h),"white"); dr=ImageDraw.Draw(sheet)
        for k,(name,im) in enumerate(thumbs):
            x,y=(k%cols)*cell_w,(k//cols)*cell_h; sheet.paste(im,(x,y)); dr.text((x+3,y+im.height+4),name[:48],fill="black")
        sheets+=1; sheet.save(fdir/f"contact_{sheets:02d}.jpg",quality=85)
    print(f"{sheets} contact sheet(s) em {fdir}/contact_NN.jpg ({len(files)} frames)"); return 0

def cmd_docx(a):
    from docx import Document
    from docx.enum.section import WD_ORIENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Inches, Pt, RGBColor
    d=load_doc(a); w=work(a.name); fdir=Path(d["frames_dir"])
    NAVY,GRAY=RGBColor(0x1F,0x3A,0x93),RGBColor(0x88,0x88,0x88); img_w=Inches(d.get("img_width_in",2.35))
    doc=Document(); sec=doc.sections[0]; sec.orientation=WD_ORIENT.LANDSCAPE
    sec.page_width,sec.page_height=Inches(11),Inches(8.5)
    sec.left_margin=sec.right_margin=Inches(0.8); sec.top_margin=sec.bottom_margin=Inches(0.7)
    for sname,size,color in (("Title",26,"17365D"),("Heading 1",14,"366091"),("Heading 2",13,"4F81BD")):
        st=doc.styles[sname]; st.font.name,st.font.size="Calibri",Pt(size); st.font.color.rgb=RGBColor.from_string(color)
        if sname!="Title": st.font.bold=True
    doc.styles["Normal"].font.name="Calibri"
    def small(text,italic=True,size=9.5):
        p=doc.add_paragraph(); r=p.add_run(text); r.italic,r.font.size=italic,Pt(size); return p
    def fala(f,lang):
        p=doc.add_paragraph(); r=p.add_run(f"{f['falante']}: "); r.bold,r.font.color.rgb=True,NAVY; p.add_run(f[lang])
    def bloco_h1(b): doc.add_heading(f"BLOCO {b['n']} - {b['titulo']}  [{b['inicio']} - {b['fim']}]",level=1)
    def mini_h2(b,k,mb): doc.add_heading(f"{b['n']}.{k}   {mb['inicio']} -> {mb['fim']}",level=2)
    doc.add_heading(d["titulo"],level=0); small(d["fonte"]); small(d["nota_prints"])
    small("Falantes: "+" . ".join(d["falantes"]),italic=False)
    if d.get("correcoes_asr"): small("Correcoes de transcricao (ASR): "+d["correcoes_asr"])
    doc.add_heading(f"Estrutura da VSL ({len(d['blocos'])} blocos)",level=1)
    for b in d["blocos"]: small(f"BLOCO {b['n']} - {b['titulo']}  -  {b['inicio']} -> {b['fim']}",italic=False,size=10)
    doc.add_heading(d.get("titulo_parte1","PARTE 1 - TRANSCRICAO EM INGLES POR BLOCOS"),level=0)
    for b in d["blocos"]:
        bloco_h1(b)
        for k,mb in enumerate(b["mini"],1):
            mini_h2(b,k,mb)
            for f in mb["falas"]: fala(f,"en")
    doc.add_paragraph()
    doc.add_heading("LER AQUI",level=0)
    doc.add_heading(d.get("titulo_parte2","PARTE 2 - TRADUCAO PT-BR + PRINTS"),level=0)
    n_frames=n_caps=0
    for b in d["blocos"]:
        bloco_h1(b)
        for k,mb in enumerate(b["mini"],1):
            mini_h2(b,k,mb); prints=mb.get("prints",[])
            if prints:
                rows=(len(prints)+1)//2; t=doc.add_table(rows=rows,cols=2)
                for i,pr in enumerate(prints):
                    cell=t.cell(i//2,i%2); pimg=cell.paragraphs[0]; pimg.alignment=WD_ALIGN_PARAGRAPH.CENTER
                    fpath=fdir/pr["arquivo"]
                    if fpath.is_file(): pimg.add_run().add_picture(str(fpath),width=img_w); n_frames+=1
                    else: pimg.add_run(f"[FRAME INDISPONIVEL em {pr['ts']}]").italic=True
                    pc=cell.add_paragraph(); pc.alignment=WD_ALIGN_PARAGRAPH.CENTER
                    rc=pc.add_run(f"[{pr['ts']}] {pr['legenda']}"); rc.italic,rc.font.size=True,Pt(8.5); rc.add_break()
                    rf=pc.add_run(pr["arquivo"]); rf.font.size,rf.font.color.rgb=Pt(7),GRAY; n_caps+=1
                doc.add_paragraph()
            cenas=mb.get("cenas_texto",[])
            if cenas:
                ph=doc.add_paragraph(); rh=ph.add_run(d.get("cenas_texto_titulo",
                    "Cenas sem imagem (localizar no video original):"))
                rh.bold,rh.font.size,rh.font.color.rgb=True,Pt(8.5),GRAY
                for c in cenas:
                    pc=doc.add_paragraph(style="List Bullet"); rc=pc.add_run(f"{c['ts']} - {c['descricao']}")
                    rc.italic,rc.font.size=True,Pt(8.5)
                doc.add_paragraph()
            for f in mb["falas"]: fala(f,"pt")
    notas=d.get("notas")
    if notas:
        doc.add_page_break(); doc.add_heading("NOTAS DE ADAPTACAO",level=1)
        for titulo,chave in (("Adaptacoes culturais","adaptacoes_culturais"),("Personagens renomeados","personagens_renomeados"),
            ("Conversoes de moeda/medida","conversoes"),("Pontos com duvida","duvidas"),
            ("Erros de transcricao corrigidos","correcoes_asr"),("Inconsistencias no original","inconsistencias")):
            doc.add_heading(titulo,level=2); itens=notas.get(chave) or []
            if not itens: doc.add_paragraph("Nenhuma.")
            for it in itens: doc.add_paragraph(it,style="List Bullet")
    out=w/d.get("arquivo_saida",f"{a.name}_VSL__Transcricao_EN__Traducao_PTBR__Prints.docx"); doc.save(out)
    n_mini=sum(len(b["mini"]) for b in d["blocos"])
    print(f"Doc: {out} - {len(d['blocos'])} blocos, {n_mini} mini-blocos, {n_frames} frames / {n_caps} legendas"); return 0

def cmd_verify(a):
    d=load_doc(a); fdir=Path(d["frames_dir"]); errs=[]; last_end=n_prints=n_falas=0; last_end=-1
    for b in d["blocos"]:
        if ts_to_sec(b["inicio"])<last_end-1: errs.append(f"BLOCO {b['n']} comeca antes do fim do anterior")
        prev=ts_to_sec(b["inicio"])-1
        for k,mb in enumerate(b["mini"],1):
            s,e=ts_to_sec(mb["inicio"]),ts_to_sec(mb["fim"])
            if s<prev-1: errs.append(f"{b['n']}.{k} comeca antes do mini anterior")
            if e<s: errs.append(f"{b['n']}.{k} termina antes de comecar")
            prev=e
            if not mb.get("falas"): errs.append(f"{b['n']}.{k} sem falas")
            for f in mb.get("falas",[]):
                n_falas+=1
                for lang in ("en","pt"):
                    if not f.get(lang,"").strip(): errs.append(f"{b['n']}.{k} fala sem texto '{lang}'")
                if f.get("falante") not in d["falantes"]: errs.append(f"{b['n']}.{k} falante fora da lista: {f.get('falante')}")
            for pr in mb.get("prints",[]):
                n_prints+=1; t=ts_to_sec(pr["ts"])
                if not (s-2<=t<=e+2): errs.append(f"{b['n']}.{k} print {pr['ts']} fora do intervalo")
                if not (fdir/pr["arquivo"]).is_file(): errs.append(f"{b['n']}.{k} arquivo ausente: {pr['arquivo']}")
                if not re.match(r"^b\d{2}_[a-z0-9_]+_\d{2}-\d{2}-\d{2}\.jpg$",pr["arquivo"]):
                    errs.append(f"{b['n']}.{k} nome fora do padrao: {pr['arquivo']}")
                if not pr.get("legenda","").strip(): errs.append(f"{b['n']}.{k} print {pr['ts']} sem legenda")
        last_end=ts_to_sec(b["fim"])
    print(f"{len(d['blocos'])} blocos, {n_falas} falas, {n_prints} prints.")
    if errs:
        print(f"{len(errs)} problema(s):"); [print(" -",e) for e in errs]; return 1
    print("Verificacao OK."); return 0

def main():
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest="cmd",required=True)
    sub.add_parser("check").set_defaults(fn=cmd_check)
    for name,fn in (("prep",cmd_prep),("audio",cmd_audio)):
        s=sub.add_parser(name); s.add_argument("video"); s.add_argument("--name",required=True); s.set_defaults(fn=fn)
    s=sub.add_parser("transcribe"); s.add_argument("--name",required=True); s.add_argument("--lang",default="en")
    s.add_argument("--audio-url"); s.add_argument("--end-ms",type=int); s.set_defaults(fn=cmd_transcribe)
    s=sub.add_parser("frames"); s.add_argument("video"); s.add_argument("--name",required=True)
    s.add_argument("--doc"); s.add_argument("--every",type=int,default=60); s.add_argument("--extra",nargs="*",default=[])
    s.add_argument("--scale",type=int); s.set_defaults(fn=cmd_frames)
    s=sub.add_parser("sheet"); s.add_argument("--name",required=True); s.add_argument("--cols",type=int,default=4)
    s.add_argument("--rows",type=int,default=5); s.set_defaults(fn=cmd_sheet)
    for name,fn in (("docx",cmd_docx),("verify",cmd_verify)):
        s=sub.add_parser(name); s.add_argument("--name",required=True); s.add_argument("--doc"); s.set_defaults(fn=fn)
    a=p.parse_args(); sys.exit(a.fn(a))

if __name__=="__main__": main()
```
</details>

---

## FASE 1 — Entrada e download
- Pergunte, se não vier: **idioma** do vídeo (`en`/`pt`), **mercado** de destino, e se há **trecho** (ex.: só a lead 0:00–1:18).
- **Google Drive** → baixe pela URL de download direto:
  `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`
  (`<ID>` é o trecho `/d/<ID>/` do link). Se der "Quota exceeded", peça ao usuário para copiar o arquivo para o Drive dele e compartilhar, ou enviar outro link.
- **Loom** → pegue a URL do `.mp4` do CDN; se não conseguir, peça o arquivo.
- `python3 vsl.py prep "<video>" --name NOME` → cria a pasta e anota duração/resolução.

## FASE 2 — Transcrição (AssemblyAI)
```
python3 vsl.py check
python3 vsl.py transcribe --name NOME --lang en --audio-url "<URL_DOWNLOAD_DIRETO>"
```
- **Prefira `--audio-url`** (manda a URL direto para a AssemblyAI). Só use upload de arquivo local (`audio` + `transcribe` sem `--audio-url`) se não houver URL pública.
- Gera `transcricao_raw.json` (palavras com `start/end` em ms + `utterances` com speaker), `segments.json`, `transcricao.md`.
- Trecho específico: `--end-ms` (ex.: `146000` = 2:26).

## FASE 3 — Frames de referência (1 fps) e leitura
Extraia um quadro por segundo e monte contact sheets para **enxergar o vídeo inteiro**:
```
mkdir -p VSL-Pipeline-NOME/full
ffmpeg -i "<video>" -vf fps=1,scale=-2:720 VSL-Pipeline-NOME/full/%05d.jpg
```
Monte folhas de contato (ex.: 1 quadro a cada 2 s, 8 colunas) e **analise todas**. É aqui que você identifica: quem fala, letterings na tela, provas, produto, animações, pessoas famosas (reais ou deepfake) e cenas que precisam de descrição.

## FASE 4 — Falantes e blocos (seu julgamento)
- Confira cada falante **pelos frames**, não só pelo texto.
- **Ads/micros curtos**: cada vídeo = **1 bloco**, com mini-blocos dentro.
- **VSL longa**: um bloco por seção (Gancho, Lead, História, Mecanismo, Criação do Produto, Oferta, CTA, Garantia, FAQ).
- Mini-blocos de **≤42 s**; junte a cauda curta (<15 s) ao anterior.
- Corrija erros óbvios do ASR (nomes próprios, termos) e registre em `correcoes_asr`. Onde o áudio corta e o **lettering** completa a frase, use o lettering e anote.

## FASE 5 — Tradução fiel
- **Não melhore, não corte, não adicione.** Redundância em VSL é proposital. Frase fraca continua fraca.
- Mantenha: nomes de pessoas/marcas, **dólares**, **polegadas/libras/pés** e referências dos EUA; URLs, cupons, telefones.
- Preserve o **registro** (inclusive vulgar) idêntico ao original.
- Nomes de personagem **consistentes** do início ao fim.
- Para volume grande, traduza em lotes paralelos com cabeçalhos `### bloco.mini.fala` e junte depois; confira a razão de palavras PT/EN (±0,85–1,4) para pegar corte/inchaço.
- (Opcional) adaptações culturais e conversão de medidas/moeda — só se o usuário pedir doc "adaptado"; o padrão é tradução fiel.

## FASE 6 — Escolha e extração dos prints
- Liste os prints como `(segundo, descricao_curta, legenda)`. Escolha: toda troca de falante, cada lettering/prova/produto importante, início de cada bloco, e a cada ~60 s de narração contínua.
- Nome do arquivo **obrigatório**: `bNN_descricao_HH-MM-SS.jpg` (`NN` = número do bloco; descrição só com `[a-z0-9_]`).
- Declare os prints no `doc.json` (abaixo) e extraia:
  `python3 vsl.py frames "<video>" --name NOME --doc VSL-Pipeline-NOME/doc.json`
  (ou copie do `full/<sec>.jpg` que você já tem, recortando quando precisar).

## FASE 7 — Montar o `doc.json` e gerar o `.docx`
Schema do `doc.json`:
```json
{
 "titulo": "NOME — Transcrição EN + Tradução PT-BR + Prints",
 "fonte": "Origem do vídeo, duração, como foi extraído.",
 "nota_prints": "Como os prints foram escolhidos e nomeados.",
 "correcoes_asr": "Texto com as correções do ASR (uma string).",
 "falantes": ["NARRADOR (...)", "DR. FULANO (...)"],
 "frames_dir": "VSL-Pipeline-NOME/frames",
 "img_width_in": 2.35,
 "blocos": [
   {"n": 1, "titulo": "GANCHO", "inicio": "0:00", "fim": "1:30",
    "mini": [
      {"inicio": "0:00", "fim": "0:40",
       "prints": [{"ts": "0:05", "legenda": "descrição do que aparece", "arquivo": "b01_abertura_00-00-05.jpg"}],
       "cenas_texto": [{"ts": "0:10–0:12", "descricao": "cena sem imagem: o que o editor deve colocar / que stock usar"}],
       "falas": [{"falante": "NARRADOR (...)", "en": "texto original", "pt": "tradução"}]
      }
    ]}
 ]
}
```
Notas: a chave é **`mini`** (não `minis`). Use `cenas_texto` para qualquer cena que não entre como imagem — descreva em palavras o que há na tela e que B-roll/stock cabe. Se quiser a seção de notas no fim, adicione `"notas": {...}`.
```
python3 vsl.py docx --name NOME
```

## FASE 8 — Verificação
```
python3 vsl.py verify --name NOME
soffice --headless --convert-to pdf --outdir /tmp VSL-Pipeline-NOME/NOME_VSL__*.docx
```
O `verify` checa ordem dos blocos/minis, prints dentro do intervalo, arquivo existente, padrão do nome, legenda e EN+PT presentes. Abra o PDF e **confira visualmente** antes de entregar.

---

## REGRAS DE OURO
1. Transcrição imperfeita é normal — corrija nomes/termos e marque.
2. Fidelidade total na tradução; nunca acelere nos blocos finais.
3. Consistência de nomes e termos do começo ao fim.
4. Frame falhou? Tente ±2 s; senão marque `[FRAME INDISPONÍVEL]`.
5. O doc é ferramenta: frames + timestamps + falantes = o que o editor precisa.
6. A chave de API **nunca** aparece em arquivo, log ou chat.
7. Qualidade > velocidade.

## SAÍDA FINAL (informe ao usuário)
Arquivo `.docx` entregue, duração da VSL, falantes identificados (nome e papel), nº de prints, principais correções de ASR e qualquer inconsistência do original.

## MODOS
- "Pipeline completo" → Fases 1–8.
- "Só transcreve" → Fases 1–4.
- "Transcreve e traduz (sem prints)" → 1–5 + docx sem frames.
- "Só monta o doc com prints" → 6–7 (já tem tradução).
