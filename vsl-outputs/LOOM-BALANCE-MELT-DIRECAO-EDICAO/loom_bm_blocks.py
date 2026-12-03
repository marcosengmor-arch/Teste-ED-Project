import json, re
W='VSL-Pipeline-LOOM-BM'
d=json.load(open(f'{W}/transcricao_raw.json'))
sents=[]; cur=[]
for w in d['words']:
    cur.append(w)
    if re.search(r'[.!?…]["\')]?$', w['text']) or len(cur)>60:
        sents.append(cur); cur=[]
if cur: sents.append(cur)
S=[{"start":s[0]['start'],"end":s[-1]['end'],"text":' '.join(w['text'] for w in s),"words":s} for s in sents]
ANCH=[("Salve, pessoal",None),("Então a gente vai pegar isso daqui",None),("Porque a copy ela foi modelada",None),("Então assim, tem tem várias coisas",None),
("Então perceba que o lip sync",None),("A edição dela precisa ser assim",None),("Outra parada interessante",None),("E aí aqui tem basicamente, por favor",None),
("Então eu preciso, ó, os doces",None),("Todos os estudos da VSL",None),("Aqui já é a parte dos ingredientes",None),("E outra coisa que é interessante também, tem na parte da transformação",None),
("E agora eu vou passar basicamente",None),("Apresentação no telão",None),("Então a background vai ser",None),("Aqui vai ser a entrada da expert",None),
("Outra coisa importante, interessante, aqui vai ter trecho midiático",None),("E aqui vem a demonstração",None),("E aí tem a parte do produto",None),
("Aqui é a parte de transformação",None),("Aqui tem quando ela fala que ela conseguiu",None),("E aqui vem a big offer",None),("Aqui vai ter o Diamantas",None),
("Aí aqui são os depoimentos",None),("Aqui vai ser basicamente o quiz",None),("Outra parada aqui, a gente vai dar o aplicativo",None),("Essa parte é totalmente essencial",None),
("No close a gente vai ter",None),("Aqui as partes finais",None),("E para fechar, vou passar ali rapidinho",None),("Vocês vão clicar aqui, vão assistir",None),
("E na linha de 3",None),("Aqui também coloquei referência de música",None)]
def find(phrase, after_ms):
    ph=phrase.split()
    toks=[(w['text'],w['start']) for w in d['words'] if w['start']>=after_ms]
    norm=lambda t: re.sub(r'[^\wÀ-ú]','',t.lower())
    target=[norm(x) for x in ph]
    for i in range(len(toks)-len(target)):
        if all(norm(toks[i+j][0])==target[j] for j in range(len(target))): return toks[i][1]
    return None
res=[]; after=0
for ph,_ in ANCH:
    t=find(ph,after)
    print(f"{(t or 0)//60000}:{((t or 0)//1000)%60:02d}" if t is not None else "NOT FOUND", ph)
    res.append(t); after=(t or after)+1
json.dump(res,open(f'{W}/anchors.json','w'))
