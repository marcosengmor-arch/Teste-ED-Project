import json
def load(n):
    S=json.load(open(f'VSL-Pipeline-{n}/sentences.json')); return {s['i']:s for s in S}
def ts(ms): s=ms//1000; return f"{s//60}:{s%60:02d}"
HOST="APRESENTADOR (avatar, camisa polo preta, podcast)"; INT="ENTREVISTADOR (cabelo cacheado, microfone 'F')"
ANC="ÂNCORA DE TELEJORNAL (avatar, terno escuro)"; NEU="NEUROCIENTISTA (avatar, camiseta cinza, podcast com planta ao fundo)"; INT2="ENTREVISTADOR (cabelo escuro, camisa preta)"
FIX={'Q04':{12:"It was with him that I achieved fame, wealth, and I helped more than 77,000 people unlock this inner eye."}}
SPK={'Q03':{'A':HOST,'B':INT},'Q04':{'A':ANC,'B':NEU,'C':INT2}}
def turns(n,b):
    out=[]
    for i in sorted(b):
        t=FIX.get(n,{}).get(i,b[i]['text']); sp=SPK[n][b[i]['speaker']]
        if out and out[-1]['spk']==sp and len(out[-1]['en'])<700:
            out[-1]['en']+=' '+t; out[-1]['end']=b[i]['end_ms']
        else: out.append({"spk":sp,"start":b[i]['start_ms'],"end":b[i]['end_ms'],"en":t})
    return out
CH={n:turns(n,load(n)) for n in ('Q03','Q04')}
json.dump(CH,open('VSL-Pipeline-ADS9/chunks.json','w'),ensure_ascii=False,indent=1)
for n,C in CH.items():
    for c in C: print(n,ts(c['start']),c['spk'][:12],len(c['en']),c['en'][:70])
