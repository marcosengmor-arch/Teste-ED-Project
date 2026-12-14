import json, re
W='VSL-Pipeline-HONEYPOWER'
S=json.load(open(f'{W}/sentences.json')); by={s['i']:s for s in S}
fix={
 4:"And it has nothing to do with penis pumps, pills, surgery, or any of that stuff that makes you sound like a dreamer.",
 19:"Over the next 3 minutes, you'll see how regular guys are gaining 3 to 4.2 inches in less than 12 days, and exactly what they're doing to last over 60 minutes of wild sex.",
 32:"That's when we came across a video of the Amazon founder talking about what he'd discovered.",
 89:None, 90:"Dr. Yoshinori Osumi, a Japanese physician trained at the University of Tokyo, who dedicated his career to studying erectile dysfunction right here in the United States.",
 93:None, 94:"But Dr. Osumi proved something different.",
 98:None, 99:"Dr. Osumi discovered the real cause, and his findings were systematically erased from the scientific conversation.",
 116:None,117:"And when Dr. Osumi compared that explosion with the other data, the pattern was impossible to ignore.",
 119:None,120:"Dr. Osumi called them xenotoxins.",
 128:None,129:"Here's Dr. Osumi's answer, as recorded in his files.",
 173:None,174:"Find Dr. Osumi.",
 178:"While men across the Western world start losing their sexual potency in their 40s, men in these Himalayan villages remain sexually vigorous well into their 80s.",
 182:None,183:"Dr. Osumi had spent years trapped in the American medical system, the very system whose flawed foundations he'd exposed himself.",
 189:"In the highest regions of the Himalayas lives a rare species of giant bee, the largest bee in the world. These bees feed on flowers that grow nowhere else on the planet and produce a thick, dark, reddish honey that locals call mad honey.",
 196:"This red honey contains the highest natural concentration of icariin ever found, a rare enzyme that acts like a biological super hydrogen peroxide, capable of clearing toxic plaque in just a few days.",
 200:"But red honey releases icariin, which performs that same function inside your body.",
 209:"It goes straight to the toxic plaques clogging your blood vessels and dissolves them, thanks to the action of icariin and its natural peroxide.",
 212:None,213:"But Dr. Osumi knew that red honey alone wasn't enough.",
 220:"First, the red honey clears away the plaque thanks to icariin, which works like hydrogen peroxide.",
 223:"This is the exact ritual that kept those Himalayan men sexually potent for 100 years, combined with the years of experience of a physician as renowned as Dr. Osumi.",224:None,
 229:"Inside this container filled with clear liquid, we have pure icariin in its most concentrated form.",
 232:"Watch what happens when icariin comes into contact with these toxins.",
 244:"The red honey formula every morning as soon as I woke up on an empty stomach.",
 337:"That's where the icariin is concentrated and combined with Brazilian L-citrulline, Peruvian maca, and African tribulus in the exact proportions Dr. Osumi spent years perfecting.",338:None,
 359:"After Jeff gave me a bottle of HoneyPower, I started filming 4 scenes back to back.",
 363:None,364:"But the real proof came from Dr. Mehmet Oz.",
 366:"Then I personally handed him a bottle of HoneyPower.",
 372:"I personally tested the HoneyPower treatment on a 79-year-old volunteer with diabetes and high blood pressure.",
 390:"HoneyPower is gonna save marriages all across America.",
 391:"With Oz's support, HoneyPower was ready to reach every American man who wanted to reclaim his masculinity.",
 396:"Because HoneyPower doesn't just give you powerful erections, it also gets your body producing testosterone in abundance.",
 417:None,418:"Dr. Osumi had to submit scientific evidence for every single ingredient to achieve something almost no one else can: the FDA Certificate of Efficacy.",
 425:"I got my hands on a few bottles of HoneyPower.",
 432:"HoneyPower delivers fast results, but if you want to get rid of the problem once and for all and enjoy all the benefits, especially the 2 to 3 inch increase in size, you need to completely eliminate those plaques.",
 434:"The problem is that even though HoneyPower is manufactured in the United States, the red honey comes directly from Himalayan villages where I built that harvesting station, and that takes time.",
 435:"After the first group of men managed to get their hands on HoneyPower, we went through long stretches with no stock available.",
 437:"Actually, even better performance. Until recently, I couldn't keep my dick hard for more than 5 minutes.",
 443:None,444:"HoneyPower became so popular that America's most respected urologist, Dr. Rena Malik, recorded a video calling it the safest and most effective formula in the world.",
 459:"Every dollar raised through HoneyPower goes back to the Bezos Foundation to produce more bottles, harvest more red honey in Nepal, and get this product into the hands of as many American men as possible before Pfizer takes us off the market.",
 482:"That means you secure your 6-bottle supply, take every single gummy until you've finished the entire supply, and if you don't notice a difference in your erections or see an increase of 2 to 3 inches in size, just send us an email or give us a call, and every penny will be refunded straight to your account.",
 500:"For the man who's one argument away from losing the only woman who ever loved him. That's why I asked the Foundation to lower the price to $189 per bottle, the lowest price we've ever charged and the lowest we'll ever charge in the future.",
 564:None,565:"Hello, I'm Dr. John Samadi.",
 568:None,569:"Recently, I've incorporated HoneyPower, formulated by Dr. Osumi, into my treatment protocol.",
 577:"So, to make your decision easier and make your woman scream even louder, anyone who claims the 3 or 6-bottle package today will receive 3 exclusive bonuses. Bonus number 1 is Johnny Sins' course on how to last more than 60 minutes in bed.",
 589:"These aren't pickup lines, it's not fake charm. It's a psychological script that taps into her deepest sexual instincts.",
 610:None,611:"The story of the richest man in the world who failed in his own bed. I showed you the science, Dr. Osumi, the xenotoxin plaques clogging your blood vessels, the demonstration in my laboratory, and the 37,000 men who died last year because of blue pills.",
 654:"The kind of man women look at twice when he walks down the street.",655:None,
 664:"If you're still here, let me answer some of the questions I've been getting.",
 668:"Will HoneyPower work for me?",670:"HoneyPower was developed for men of all ages.",
 674:"The icariin in red honey dissolves this plaque and restores full blood flow.",
 684:"Does HoneyPower increase penis size?",693:"Can I take HoneyPower?",695:"That's one of HoneyPower's biggest advantages over pharmaceutical medications.",
 696:"Unlike pills with dangerous side effects, HoneyPower is 100% natural and safe for men with diabetes, high blood pressure, or high cholesterol.",
 709:"It's simple.",
}
for i,t in fix.items():
    if t is None: del by[i]
    else: by[i]['text']=t
for s in by.values(): s['text']=s['text'].replace('Honey Power','HoneyPower')
# speakers
APR1="APRESENTADORA 1 (avatar, loira, top verde, cadeira vermelha)"
APR2="APRESENTADORA 2 (avatar, loira, cardigã bege, escritório)"
ESP="ESPOSA DO ATOR PORNÔ (avatar, morena, top verde)"
JEFF="JEFF BEZOS (avatar deepfake, polo preta, fundo escuro)"
OSU="DR. YOSHINORI OSUMI (avatar deepfake, óculos, terno cinza)"
JOSH="JOSH, 73 ANOS (depoimento, camisa listrada)"
WIFE1="ESPOSA (depoimento, loira, fundo com plantas)"
CAR="HOMEM DE ÓCULOS ESCUROS (depoimento, dentro do carro)"
ACTRESS="ATRIZ PORNÔ (depoimento, loira na banheira)"
ACTOR="ATOR PORNÔ (depoimento, camiseta branca, microfone de podcast)"
OZ="DR. MEHMET OZ (avatar deepfake, terno, gravata vermelha, microscópio)"
MUSK="ELON MUSK (avatar deepfake, jaqueta de couro, podcast)"
ROCK="DWAYNE 'THE ROCK' JOHNSON (avatar deepfake, fones, óculos)"
GIB="MEL GIBSON (avatar deepfake, podcast, cortina vermelha)"
MALIK="DRA. RENA MALIK (avatar deepfake, blusa vermelha)"
WIFE2="ESPOSA (depoimento, loira de óculos escuros, ao ar livre)"
COWBOY="HOMEM DE CHAPÉU DE COWBOY (depoimento)"
YACHT="CONVIDADO DO IATE (depoimento, polo listrada)"
SAMADI="DR. SAMADI (avatar deepfake, camisa branca)"
BEARD="HOMEM DE BARBA, CAMISA AMARELA (depoimento)"
SPK={'A':APR1,'B':APR2,'C':ESP,'D':JEFF,'E':OSU,'F':JOSH,'G':WIFE1,'H':CAR,'I':ACTRESS,'J':ACTOR,'K':MUSK,'L':ROCK,'M':GIB,'N':MALIK,'O':WIFE2,'P':COWBOY,'Q':YACHT,'R':SAMADI}
over={}
for i in range(360,363): over[i]=ACTOR
for i in range(372,390): over[i]=OZ
over[539]=COWBOY
for i in range(590,594): over[i]=BEARD
def spk(i): return over.get(i, SPK[by[i]['speaker']])
BL=[(0,"LEAD 1 – 'o homem de 3 pernas': o truque natural dos atores pornô, até 5 polegadas a mais, toxinas silenciosas na comida americana"),
 (19,"LEAD 2 – 'nos próximos 3 minutos': de 3 a 4,2 polegadas em 12 dias; a esposa do ator pornô e o truque da água oxigenada"),
 (62,"A HISTÓRIA DO JEFF – fundo do poço, Mackenzie foi embora, a promessa; 30 milhões de homens com DE e os números desde 1970"),
 (87,"DR. OSUMI – o médico apagado da história, a causa real escondida, o cálculo da indústria e o banimento dos EUA"),
 (109,"OS NÚMEROS E AS XENOTOXINAS – 600% em 20 anos, o que mudou nos anos 60 e 70 (pesticidas, ultraprocessados, plástico)"),
 (137,"O MECANISMO – placas tóxicas nos vasos do pênis, a ereção é sangue, a analogia da rodovia e o exame de centenas de homens"),
 (163,"POR QUE O VIAGRA NÃO RESOLVE – força a passagem sem tirar a placa, 37.000 infartos e AVCs, 'encontrem o Dr. Osumi' no Nepal"),
 (189,"O MEL VERMELHO DO HIMALAIA – a abelha gigante, o mad honey sagrado, icariin ('super água oxigenada biológica') e os soldados americanos"),
 (213,"OS 4 COMPOSTOS – mel vermelho + L-citrulina da melancia brasileira + maca + tribulus: 4 passos, reversão completa"),
 (226,"DEMONSTRAÇÃO NO LABORATÓRIO – icariin puro vs. xenotoxinas nos béqueres, 'desaparecem na hora' e o escudo contra novos bloqueios"),
 (239,"O PRIMEIRO VOLUNTÁRIO – ereção às 4 da manhã no 3º dia, a noite com Lauren, de 5,8 para 7,4 polegadas, a Bezos Foundation"),
 (272,"DEPOIMENTOS – Josh (73 anos), a esposa que não abre mais a gaveta de brinquedos e o homem no carro ('por que a vovó vive rindo?')"),
 (299,"AMEAÇAS E A LIGAÇÃO – a oferta de $2 bilhões da Pfizer, o CEO do laboratório, 'faremos nós mesmos', Nepal, lab em Woodinville, nasce o HoneyPower"),
 (344,"PROVA COM ATORES PORNÔ E DR. OZ – atriz e ator (4 cenas seguidas), o teste do Dr. Oz num voluntário de 79 anos com diabetes"),
 (392,"TESTOSTERONA E FEROMÔNIOS + ELON MUSK – androstenona e androstenol, 'as mulheres vão te olhar diferente', 'tenho 14 filhos'"),
 (412,"FDA CERTIFICATE OF EFFICACY + THE ROCK – 'aprovação da FDA é fácil', 100% de resultado em 10.000 pacientes, 'Jeff não brinca com isso'"),
 (431,"6 MESES DE USO, ESTOQUE E MAIS DEPOIMENTOS – 'o truque dos atores pornô', Mel Gibson, Dra. Rena Malik ('a fórmula mais segura do mundo')"),
 (456,"QUANTO CUSTA? – 'não ganho um centavo', imagine acordar duro, o custo de não agir, depoimento da esposa, garantia de 60 dias"),
 (492,"O PREÇO – de $1.000 para $500, $189 por frasco, o subsídio de 4 em 6 frascos, os 20 primeiros com reembolso total e fim de semana no iate"),
 (518,"A OFERTA – $49 por frasco (66% off), botão verde, $294 vs $1.134, checkout com criptografia do JPMorgan Chase, depoimento do cowboy"),
 (546,"CTA '3, 2, 1, VAI!' + IATE E DR. SAMADI – pegue o cartão, o convidado do iate e a hostess Lana, o urologista de Harvard/Johns Hopkins"),
 (575,"OS 3 BÔNUS – 77% dos frascos reservados, curso do Johnny Sins (60 minutos), Guia Proibido de Posições Brasileiras, Pheromone Script"),
 (604,"RECAP E URGÊNCIA – 'você pode não achar esta página de novo', a história toda em 1 minuto, o vídeo derrubado 2 vezes"),
 (638,"AS 2 ESCOLHAS – fechar o vídeo e ver a esposa se afastar, ou clicar: dia 3, dia 7, mês 6, $294 vs $1.134"),
 (664,"FAQ – Phil, 80 anos; quanto tempo para resultados; aumenta o tamanho?; marido de 69 anos; pressão alta e diabetes; dieta; entrega discreta; como começar")]
MAXS=42
def tsd(ms): s=int(ms//1000); return f"{s//60}:{s%60:02d}"
ids=sorted(by)
blocos=[]
for bi,(st,tit) in enumerate(BL):
    en=BL[bi+1][0] if bi+1<len(BL) else 10**9
    sids=[i for i in ids if st<=i<en]
    minis=[];cur=[]
    for i in sids:
        if cur and (by[i]['end_ms']-by[cur[0]]['start_ms'])/1000>MAXS: minis.append(cur);cur=[]
        cur.append(i)
    if cur:
        if minis and (by[cur[-1]]['end_ms']-by[cur[0]]['start_ms'])/1000<15: minis[-1]+=cur
        else: minis.append(cur)
    mb=[]
    for m in minis:
        falas=[]
        for i in m:
            sp=spk(i)
            if falas and falas[-1]['falante']==sp: falas[-1]['en']+=' '+by[i]['text']
            else: falas.append({"falante":sp,"en":by[i]['text'],"pt":""})
        mb.append({"inicio":tsd(by[m[0]]['start_ms']),"fim":tsd(by[m[-1]]['end_ms']),"prints":[],"falas":falas})
    blocos.append({"n":bi+1,"titulo":tit,"inicio":mb[0]['inicio'],"fim":mb[-1]['fim'],"mini":mb})
json.dump(blocos,open(f'{W}/blocos_phase1.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/falas_en.txt','w') as f:
    for b in blocos:
        f.write(f"\n## BLOCO {b['n']} — {b['titulo']}\n")
        for k,m in enumerate(b['mini'],1):
            for j,fa in enumerate(m['falas'],1):
                f.write(f"### {b['n']}.{k}.{j} [{m['inicio']}-{m['fim']}] {fa['falante']}\n{fa['en']}\n\n")
print(len(blocos),'blocos',sum(len(b['mini']) for b in blocos),'minis',sum(len(m['falas']) for b in blocos for m in b['mini']),'falas')
