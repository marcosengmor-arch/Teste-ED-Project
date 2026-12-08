import sys, re, os
sys.path.insert(0,'/tmp/claude-0/s/318060821416/scratchpad')
from round3 import F, FIX, wc, B
exec(open('/tmp/claude-0/s/318060821416/scratchpad/round3b.py').read().split("docs={k:load(k)")[0].split("F2=")[1].join(["F2=",""]) if False else "")
# re-declare F2 and X by importing round3b source pieces
src=open('/tmp/claude-0/s/318060821416/scratchpad/round3b.py').read()
ns={}
exec(src.split("docs={k:load(k)")[0], {**globals(), **ns}, ns)
F2=ns['F2']; X=ns['X']
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_COLOR_INDEX
RATE=12292/3790*60; LEAD=1064
def mmss(w): s=round(w/RATE*60); return f'{s//60:02d}:{s%60:02d}'
TITLES={'back':'BACKGROUND (Huberman + Mike + Lakiha + Discovery)','mkt':'MECANISMO (Tese + MUF + MUS1 + MUS2)','pbu':'PRODUCT BUILD UP (BU1 + BU2)','bo':'BIG OFFER (até o $49)'}
# extra tag/ref removals tied to deleted turns: speech line numbers of tags to strike
TAGDEL={'back':{17,32,34},'mkt':set(),'pbu':set(),'bo':set()}
# refs to drop: the ref lines that follow these speech lines (in txt order)
REFDEL={'back':{17},'mkt':set(),'pbu':set(),'bo':set()}

def items_for(doc):
    d={}
    for dd,lines,label,new in F2+X:
        if dd!=doc: continue
        for i,l in enumerate(lines): d[l]=('merge',lines,i,new)
    return d

def build(doc):
    paras=[p for p in open(f'{B}/{doc}.txt',encoding='utf-8').read().split('\n')]
    seq=[]; n=0; last_speech=None
    for p in paras:
        if not p.strip(): continue
        if p.startswith('[Referência'):
            seq.append(('ref',None,p,last_speech))
        else:
            n+=1; seq.append(('sp',n,p,None)); last_speech=n
    fx=FIX[doc]; ed=items_for(doc)
    events=[]  # (kind, [orig], new)
    for kind,n,p,after in seq:
        if kind=='ref':
            if after in REFDEL[doc]: events.append(('del',[p],None))
            else: events.append(('ref',[p],None))
            continue
        text = fx[n] if n in fx else p
        if text is None: continue  # his fix removed it (plain)
        if n in TAGDEL[doc]: events.append(('del',[text],None)); continue
        if n in ed:
            kind2,lines,i,new=ed[n]
            if i==0:
                origs=[(fx[l] if l in fx else None) for l in lines]
                origs=[o if o is not None else (fx.get(l,'__KEEP__')) for l,o in zip(lines,origs)]
                # fetch originals text by speech number
                origs=[]
                for l in lines:
                    t = fx[l] if l in fx else [q for k,m,q,_ in seq if m==l][0]
                    if t: origs.append(t)
                events.append(('del',origs,None) if new is None else ('adapt',origs,new))
            continue
        events.append(('tag' if text.startswith('[') else 'keep',[text],None))
    return events

def final_text(ev):
    out=[]
    for k,o,n in ev:
        if k in('keep','tag','ref'): out.append(o[0])
        elif k=='adapt': out.append(n)
    return out
def run(par,t,color=None,strike=False,bold=False,size=11):
    r=par.add_run(t); r.font.size=Pt(size); r.bold=bold
    if color: r.font.highlight_color=color
    if strike: r.font.strike=True
d=Document(); d.styles['Normal'].font.name='Calibri'; d.styles['Normal'].font.size=Pt(11)
h=d.add_paragraph(); run(h,'BULL SODA RISE — Pitch — rodada 3 de cortes (modo sugestão)',bold=True,size=14)
p=d.add_paragraph(); run(p,'Base: seus 4 docs "short_*_2", já com os 3 ajustes da rodada anterior aplicados sem marcação (Lakiha duplicada, "millimeter", loop do touro).',size=10)
p=d.add_paragraph(); run(p,'Legenda: ',bold=True,size=10); run(p,'riscado em vermelho',WD_COLOR_INDEX.RED,strike=True,size=10); run(p,' = sai.  ',size=10); run(p,'amarelo',WD_COLOR_INDEX.YELLOW,size=10); run(p,' = adaptado (original riscado logo acima).  Sem marcação = mantido.',size=10)
rows=[]; acc=LEAD; os.makedirs(f'{B}/out',exist_ok=True); stats={}
for doc in ['back','mkt','pbu','bo']:
    ev=build(doc); fin=final_text(ev)
    before=0
    for k,o,n in ev:
        if k in('keep','tag','ref','del'): before+=sum(wc(x) for x in o)
        elif k=='adapt': before+=sum(wc(x) for x in o)
    after=sum(wc(t) for t in fin); acc+=after; rows.append((doc,before,after,acc))
    d.add_page_break(); h=d.add_paragraph(); run(h,TITLES[doc],bold=True,size=13)
    nd=na=0
    for k,o,n in ev:
        if k=='ref': q=d.add_paragraph(); run(q,o[0],size=9)
        elif k=='tag': q=d.add_paragraph(); run(q,o[0],bold=True,size=10)
        elif k=='keep': q=d.add_paragraph(); run(q,o[0])
        elif k=='del':
            for t in o: q=d.add_paragraph(); run(q,t,WD_COLOR_INDEX.RED,strike=True)
            nd+=1
        elif k=='adapt':
            for t in o: q=d.add_paragraph(); run(q,t,WD_COLOR_INDEX.RED,strike=True)
            q=d.add_paragraph(); run(q,n,WD_COLOR_INDEX.YELLOW); na+=1
    stats[doc]=(nd,na)
    open(f'{B}/out/BSR_R3_{doc}.md','w',encoding='utf-8').write('\n\n'.join(fin)+'\n')
d.save(f'{B}/out/BSR_VSL_PITCH_rodada3_sugestao.docx')
lines=['# BSR pitch — rodada 3 (contagem)','',f'Taxa {RATE:.1f} ppm. Lead 01 intacta: {LEAD} = {mmss(LEAD)}.','','| Bloco | Antes | Depois | Acumulado | Marca |','|---|---|---|---|---|']
for doc,b,a,ac in rows: lines.append(f'| {TITLES[doc]} | {b} | {a} | {ac} | {mmss(ac)} |')
tb=sum(r[1] for r in rows); ta=sum(r[2] for r in rows)
lines+=['',f'Corpo {tb} → {ta} (−{tb-ta}). Total com lead {ta+LEAD} → $49 em **{mmss(ta+LEAD)}**.','Marcações: '+', '.join(f'{k}: {v[0]} saídas, {v[1]} adaptações' for k,v in stats.items())]
open(f'{B}/out/BSR_R3_Contagem.md','w',encoding='utf-8').write('\n'.join(lines)+'\n'); print('\n'.join(lines))
