from round3 import *
# firm list without credentials
F2=[x for x in F if x[2]!="Credenciais do Huberman"]
X=[ # extra Background/story cuts
 ('back',(8,),"Algo acontece no pau… até seis meses atrás","Because something is happening inside the dick of almost every American man past 40. It turns flesh that woke up at 5 in the morning without asking into something soft, gray and dead. No pain. No warning. And not one doctor had named it. Until six months ago."),
 ('back',(9,10),"Apresentação do Mike","This story starts with a friend from my gym in LA. Mike Tyson. Yeah. That Mike Tyson. Youngest heavyweight champion in history. Shirtless at 58 with more muscle than my listeners at 30. Nature's exception, I thought. Until 6:04 one morning, three weeks after Arlington."),
 ('back',(15,),"\"Hold on to that line…\"",None),
 ('back',(16,),"Voo para o Texas","When Mike called, I flew to Texas the same day. Canceled 14 episodes, gave back a 2-million-dollar check. But before the science, hear it from his mouth. Then from hers. Because what she confessed about the other guy changed everything."),
 ('back',(18,),"\"Mike, I came as fast as I could.\"",None),
 ('back',(20,21),"Confissão de abertura do Mike",'You\'re a doctor, Andrew. Guys tell you shit they never told anybody. This one, I never told anybody. Three weeks after the biggest night of my life, I called you crying: my dick hadn\'t gotten up in two years. And it doesn\'t collapse all at once.'),
 ('back',(23,),"\"I'd swallow it…\"","And I'd swallow it, roll over, and listen to her breathing slow until she fell asleep. 17 years with that woman. I knew the taste of her pussy by heart. And now I was more scared of her than of any opponent."),
 ('back',(25,26),"Urologistas de Hollywood",'So I blew a fortune on Hollywood urologists before coming to you. The first charged me 5 grand to say: "Mike, you need Viagra." It worked three months, me watching the clock like fucking my wife was a military op. Then came the night that broke me in half.'),
 ('back',(31,33,35),"TRT: sai a interjeição do Huberman (carro furado), Mike segue direto","Because a woman being tender with the man she stopped wanting? That's the cleanest execution there is. No blood. You're just dead. Then the second doctor sold me TRT. Fifteen grand later, my liver lit up, and the limpness came back stronger. Now not even the little blue pill got anything up. Herbs, toad venom, nothing."),
 ('back',(40,),"Câmeras","So I did the most pathetic thing a man can do. My security installs cameras in every house I stay in. I opened the app looking for proof she was cheating. What I got was way worse."),
 ('back',(54,),"Lakiha \"it wasn't once\"","He fucked me rock hard for hours, like Mike never did even in his prime. I got addicted. In the house my husband paid for."),
 ('back',(59,),"Lakiha \"I left the bed\"","It was the one thing my husband couldn't give me anymore. Something inside him stopped working. I didn't divorce him, Andrew. But I left the bed."),
 ('back',(62,63),"\"Every inch\" + 2 perguntas (sai o \"What if… I'll prove it\")",'And one word kept hammering in my head. "Every inch." What the ranch hand had wasn\'t just the hardness. It was the size. So I left Fort Worth with 2 questions. What kills a man\'s tissue from inside, in silence, until it locks the erection and steals the size? And what did that ranch hand take from those bulls?'),
 ('back',(75,),"Pós-RFK","And that trail led me to the dirtiest part."),
 ('back',(76,),"Memo da Bayer",'In February 2025, an internal Bayer memo leaked. Dated 1998. Executives discussing what glyphosate did to the erectile tissue of lab rats. They knew. Footer: "No public communication. Litigation risk." Bayer paid $24 billion to close cancer lawsuits. Imagine one over mass erectile dysfunction.'),
 ('back',(86,),"Touro de $30 milhões","But one piece was still missing. That white powder on Mike's counter. The trail led to Fort Worth. Longhorn country. An elite breeding bull is worth $20, $30 million, and all that value sits in one thing: potency. Breeding at 18, the equivalent of a 75-year-old man."),
]
docs={k:load(k) for k in ['back','mkt','pbu','bo']}
for k,fx in FIX.items():
    for ln,v in fx.items(): docs[k][ln]=v
corpo=sum(wc(v) for d in docs.values() for v in d.values() if v)
def tot(items):
    s=0
    for doc,lines,label,new in items:
        old=sum(wc(docs[doc][l]) for l in lines if docs[doc].get(l)); nw=wc(new) if new else 0
        print(f'- {label}: {old} → {nw} (−{old-nw})'); s+=old-nw
    return s
RATE=12292/3790*60
def mmss(w): s=round(w/RATE*60); return f'{s//60:02d}:{s%60:02d}'
print('FIRMES sem credenciais: −', sum(sum(wc(docs[d][l]) for l in ls if docs[d].get(l))-(wc(n) if n else 0) for d,ls,_,n in F2))
print('## EXTRA BACKGROUND'); x=tot(X); print('TOTAL EXTRA −',x)
f=sum(sum(wc(docs[d][l]) for l in ls if docs[d].get(l))-(wc(n) if n else 0) for d,ls,_,n in F2)
backnow=sum(wc(v) for v in docs['back'].values() if v)
fb=sum(sum(wc(docs[d][l]) for l in ls if docs[d].get(l))-(wc(n) if n else 0) for d,ls,_,n in F2 if d=='back')
print('back hoje',backnow,'→ após firmes+extra',backnow-fb-x)
print('corpo',corpo,mmss(corpo+1064),'| firmes',corpo-f,mmss(corpo-f+1064),'| firmes+extra',corpo-f-x,mmss(corpo-f-x+1064))
