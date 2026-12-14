import json, re, os, glob
from PIL import Image, ImageDraw, ImageFont
W='VSL-Pipeline-HONEYPOWER'
import sys
EMBED_EXPLICIT='--embed-explicit' in sys.argv  # cenas explícitas com o frame real (versão só para entrega direta, não vai pro GitHub)
os.chdir('/home/user/Teste-ED-Project/work')
blocos=json.load(open(f'{W}/blocos_phase1.json'))
# merge translations
tr={}
for f in sorted(glob.glob(f'{W}/traducao_*.txt')):
    t=open(f).read()
    for m in re.finditer(r'^### (\d+)\.(\d+)\.(\d+) \[[^\]]*\] [^\n]*\n(.*?)(?=^### |\Z)',t,re.M|re.S):
        tr[(int(m[1]),int(m[2]),int(m[3]))]=m[4].strip()
miss=[]
for b in blocos:
    for k,m in enumerate(b['mini'],1):
        for j,fa in enumerate(m['falas'],1):
            pt=tr.get((b['n'],k,j))
            if not pt: miss.append((b['n'],k,j))
            else: fa['pt']=pt
print('missing',miss); assert not miss
exec(open(f'{W}/picks_hp.py').read())
def tosec(t): m,s=t.split(':'); return int(m)*60+int(s)
fd=f'{W}/frames'; os.makedirs(fd,exist_ok=True)
for f in glob.glob(f'{W}/frames/*.jpg'): os.remove(f)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
font2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
def placeholder(sec,leg,fn):
    im=Image.new('RGB',(540,720),(40,40,44)); dr=ImageDraw.Draw(im)
    dr.rectangle([20,20,519,699],outline=(180,60,60),width=4)
    y=200
    for line in ["CENA EXPLÍCITA","(imagem não reproduzida)","",f"ver vídeo em {sec//60:02d}:{sec%60:02d}",""]:
        w=dr.textlength(line,font=font); dr.text(((540-w)/2,y),line,fill=(235,235,235),font=font); y+=38
    # wrap legend
    words=leg.split(); lines=[];cur=''
    for wd in words:
        if dr.textlength(cur+' '+wd,font=font2)>480: lines.append(cur); cur=wd
        else: cur=(cur+' '+wd).strip()
    lines.append(cur)
    for line in lines[:8]:
        w=dr.textlength(line,font=font2); dr.text(((540-w)/2,y),line,fill=(200,200,200),font=font2); y+=28
    im.save(fn,quality=85)
allm=[(b['n'],m) for b in blocos for m in b['mini']]
nph=0
for p in PICKS:
    sec,slug,leg=p[0],p[1],p[2]; expl=len(p)>3
    hit=[(n,m) for n,m in allm if tosec(m['inicio'])<=sec<=tosec(m['fim'])]
    if hit: n,m=hit[0]; ts=sec
    else:
        n,m=[(n,m) for n,m in allm if tosec(m['fim'])<sec][-1]; ts=tosec(m['fim'])
    fn=f"b{n:02d}_{slug}_00-{ts//60:02d}-{ts%60:02d}.jpg"
    if expl and not EMBED_EXPLICIT:
        placeholder(sec,leg,f'{fd}/{fn}'); nph+=1
        leg="[CENA EXPLÍCITA – imagem não reproduzida; ver no vídeo original em %02d:%02d] "%(sec//60,sec%60)+leg
    else:
        if expl: nph+=1
        Image.open(f'{W}/full/{sec:05d}.jpg').save(f'{fd}/{fn}',quality=88)
    m['prints'].append({"ts":f"{ts//60}:{ts%60:02d}","legenda":leg,"arquivo":fn})
falantes=[]
for b in blocos:
    for m in b['mini']:
        for fa in m['falas']:
            if fa['falante'] not in falantes: falantes.append(fa['falante'])
doc={"titulo":"HONEYPOWER — VSL completa (0:00 → 42:48) — Transcrição EN + Tradução PT-BR + Prints",
 "fonte":"Fonte: 'honeypower.mp4' (Drive, 42:48, 576x720 vertical, 255 MB). Transcrição: AssemblyAI com identificação de falantes (18 vozes detectadas; mapeadas manualmente pelos frames). Tradução fiel: nomes, marcas, valores em dólares, polegadas e referências dos EUA mantidos como falados; registro vulgar/explícito do original preservado. Formato: dois pré-leads com apresentadoras (avatares) e a esposa de um ator pornô (0:00–5:12), depois VSL principal narrada por um avatar deepfake de Jeff Bezos (Bezos Foundation), com avatares deepfake do Dr. Yoshinori Osumi, Dr. Mehmet Oz, Elon Musk, The Rock, Mel Gibson, Dra. Rena Malik e Dr. Samadi, depoimentos de 'clientes', animações 3D de vasos/placas, b-roll do Nepal/mel vermelho, demonstração em béqueres e MUITO b-roll pornográfico explícito ao longo de todo o vídeo. Produto: HoneyPower (gomas), 6 frascos, $49/frasco ($294) vs $1.134, garantia de 60 dias, 3 bônus.",
 "nota_prints":("Timing: cada mini-bloco traz o intervalo x → y em que a fala acontece no vídeo. Prints: frames dos momentos mais importantes (narradores, deepfakes, legendas-chave, animações, provas, preços, CTA, bônus, b-roll explícito), nomeados bNN_descricao_HH-MM-SS.jpg na pasta frames/. Inclui 92 frames de b-roll pornográfico explícito (uma seleção, não todos os cortes), para mostrar como a edição alterna narrador, deepfakes e cenas explícitas." if EMBED_EXPLICIT else "Timing: cada mini-bloco traz o intervalo x → y em que a fala acontece no vídeo. Prints: frames dos momentos mais importantes (narradores, deepfakes, legendas-chave, animações, provas, preços, CTA, bônus), nomeados bNN_descricao_HH-MM-SS.jpg na pasta frames/. As cenas pornográficas explícitas (sexo/genitália) NÃO foram reproduzidas como imagem: entram como cartão cinza 'CENA EXPLÍCITA' com o timestamp e a descrição da cena na legenda, para o editor localizar no vídeo original. Cenas sugestivas sem sexo/genitália (lingerie, modelos com o frasco, casais vestidos) entram normalmente."),
 "correcoes_asr":"'Amazon Fonder' → Amazon founder; 'Dr.' + 'Yoshinori Osumi' unidos em todas as ocorrências (ASR variou Osumi/Asumi/Ozumi → padronizado 'Osumi', como pronunciado; o nome real do Nobel é Yoshinori Ohsumi); 'vicarin/icarin/icairen/acrin/Ikran' → icariin; 'their ADS' → their 80s; '4.2-inch inches' → 4.2 inches; 'penis No pumps' → penis pumps; 'Honey Power'/'HoneyPower power' → HoneyPower; 'the largest bee These bees' separado; 'the only woman who ever That's why' completado com 'loved him'; '3 exclusive Bonus number 1' separado; 'it's not fake It's a psychological' completado com 'charm' (legenda na tela 'NOT FAKE CHARM'); 'The story of I showed you' completado com a legenda na tela ('my personal story / richest / his own bed'): 'the richest man in the world who failed in his own bed'; 'Dr. John Samadi' mantido como falado. Falantes corrigidos pelos frames: 23:34–23:40 (ator pornô, não Osumi), 24:00–24:50 (Dr. Oz), 33:48 (cowboy), 36:50–37:07 (homem de barba e camisa amarela). Observação: em 21:21 ('But think about the men…') só se ouve o lado do Jeff na ligação; a voz do CEO não foi captada. Em 38:10 a frase 'I don't believe you.' está isolada no áudio (provável interjeição/corte de edição).",
 "falantes":falantes,"frames_dir":f"{W}/frames","img_width_in":2.35,"blocos":blocos}
json.dump(doc,open(f'{W}/doc.json','w'),ensure_ascii=False,indent=1)
print(len(blocos),'blocos',sum(len(b['mini']) for b in blocos),'minis',sum(len(m['prints']) for b in blocos for m in b['mini']),'prints',nph,('explícitos com imagem' if EMBED_EXPLICIT else 'placeholders'))
bad=[]
for b in blocos:
    for m in b['mini']:
        for f in m['falas']:
            r=len(f['pt'])/len(f['en'])
            if not 0.85<=r<=1.4: bad.append((b['n'],m['inicio'],round(r,2),len(f['en'])))
print('ratio flags',bad)
