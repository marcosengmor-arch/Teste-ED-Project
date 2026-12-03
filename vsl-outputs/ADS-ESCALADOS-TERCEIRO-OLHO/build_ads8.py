import json, re
from PIL import Image
def load(n):
    S=json.load(open(f'VSL-Pipeline-{n}/sentences.json')); return {s['i']:s for s in S}
def ts(ms): s=ms//1000; return f"{s//60}:{s%60:02d}"
HOST="APRESENTADOR (avatar, camisa polo preta, podcast)"; INT="ENTREVISTADOR (cabelo cacheado, microfone 'F')"
FIX={'Q01':{5:"It awakens this gland which scientists call the pineal, and ancient civilizations called the third eye. The Vatican has hidden this all this time while building a 4-meter statue to symbolize this gland.",
            17:"I charge $97 for each viewing, but now, after thousands of people donated part of the unexpected amounts of money they received after activating their third eye with this trick, I'm making this video free for the next 2 hours."},
     'Q02':{18:"I charge $97 for each viewing, but now, after thousands of people donated part of the unexpected amounts of money they received after activating their third eye with this trick, I'm making this video free for the next 2 hours."}}
def turns(n,b):
    out=[]
    for i in sorted(b):
        t=FIX.get(n,{}).get(i,b[i]['text']); sp=HOST if b[i]['speaker']=='A' else INT
        if out and out[-1]['spk']==sp and b[i]['start_ms']-out[-1]['end']<15000 and len(out[-1]['en'])<700:
            out[-1]['en']+=' '+t; out[-1]['end']=b[i]['end_ms']
        else: out.append({"spk":sp,"start":b[i]['start_ms'],"end":b[i]['end_ms'],"en":t})
    return out
PT_COMMON_MID=[
 "Por que isso nunca foi divulgado?",
 None,  # host block varies only by sentence split; filled below
]
ADS=[]
# ---------- AD 01
b=load('Q01'); C=turns('Q01',b)
print('Q01',[(c['spk'][:5],ts(c['start'])) for c in C])
b2=load('Q02'); C2=turns('Q02',b2)
print('Q02',[(c['spk'][:5],ts(c['start'])) for c in C2])
json.dump({"Q01":C,"Q02":C2},open('VSL-Pipeline-ADS8/chunks.json','w'),ensure_ascii=False,indent=1)
