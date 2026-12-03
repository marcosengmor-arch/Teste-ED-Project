import json, re, os, importlib.util
from PIL import Image
W='VSL-Pipeline-LOOM-BM'
d=json.load(open(f'{W}/transcricao_raw.json'))
anch=json.load(open(f'{W}/anchors.json'))
spec=importlib.util.spec_from_file_location('p','picks_loom_bm.py'); pm=importlib.util.module_from_spec(spec); spec.loader.exec_module(pm)
# --- frases
sents=[]; cur=[]
for w in d['words']:
    cur.append(w)
    if re.search(r'[.!?…]["\')]?$', w['text']) or len(cur)>60:
        sents.append(cur); cur=[]
if cur: sents.append(cur)
S=[{"start":s[0]['start'],"end":s[-1]['end'],"text":' '.join(w['text'] for w in s)} for s in sents]
FIX=[(r'\bLidia\b','lead'),(r'\bLidy\b','lead'),(r'Law of Attraction','lower third'),(r'as Law Eternity','os lower thirds'),(r'Law Eternity','lower third'),
 (r'Caitlin Jordan','Kathleen Jordan'),(r'Val[ée]rie B(enchinelli|escinelli|ertinelli)','Valerie Bertinelli'),(r'Valérie','Valerie'),(r'Doutora Ânia','Doutora Ania'),
 (r'a Xpechi','a expert'),(r'Xpechi','expert'),(r'nossa Expos\b','nossa expert'),(r'Aqui, Gerardo, nossa expo,','Aqui, gerando a nossa expert'),
 (r'programa da Diana Chenelli','programa da Jenna & Sheinelle'),(r'da Chanelle','da Sheinelle'),
 (r'\bDrupal\b','Drew'),(r'\bDru\b','Drew'),(r'da drill\b','da Drew'),(r'\bbureaus\b','B-rolls'),(r'Balas Melt','Balance Melt'),(r'\bVCs\b','VSLs'),
 (r'\bLP1\b','GLP-1'),(r'\bGMP1\b','GLP-1'),(r'GLP-1 em jipe','GLP-1 e GIP'),(r'(?<![A-Z])MPK\b','AMPK'),(r'\bbig off\b','big offer'),(r'Big Off\b','big offer'),
 (r'alcoolização','alcalinização'),(r'ali de 1\b','lead 1'),(r'ali de 2\b','lead 2'),(r'linha de 3\b','lead 3'),(r'Slatrings','Letterings'),
 (r'Mid Balance App','MidiBalance App'),(r'comissário da FJ','comissário da FDA'),(r'o Diamantas','o Dr. Kyle Diamantas'),(r'Dr\. Fang','Dr. Fung'),(r'Alka-Melt','AlkaMelt'),
 (r'transformação da vómito','transformação da Valerie'),(r'Desse cerco','Desse Circle'),(r'nossa velha, da nossa VSL','nossa VSL'),(r'para ideia e tudo mais','para ads e tudo mais'),
 (r'Free has been open','Oprah has been open'),(r'\bSunny\b','Sunny')]
def fix(t):
    for a,b in FIX: t=re.sub(a,b,t)
    return t
for s in S: s['text']=fix(s['text'])
def ts(ms): s=int(ms//1000); return f"{s//60}:{s%60:02d}"
B=[
("A","ABERTURA E FORMATO: o programa da Drew Barrymore","Balance Melt, 'o ritual alcalino de $1'. O 80/20 da edição é o formato: VSL inteira dentro do programa da Drew Barrymore, feita com deepfake/lip sync em cima do vídeo base (não gerar do zero). Formato 4:5, feed alongado, não 9:16."),
("A","AS 4 PERSONAGENS","Drew (apresentadora principal), Sunny Anderson (coapresentadora), Valerie Bertinelli (a celebridade) e a expert Dra. Kathleen Jordan. Takes frontais de cada uma e olhares para o lado, modelados do vídeo base."),
("A","A VSL ESCALADA DE REFERÊNCIA","A copy foi modelada com controles e a edição não pode ser inferior. Abre a VSL escalada (AlkaMelt no 'Today with Jenna & Sheinelle') no mudo: não é gerado, é lip sync em cima das personagens; o background narra a mini história da Oprah, que aqui vira a da Valerie."),
("A","TRILHA, LOGO, LEGENDA E ESTOQUES","Trilha mais para cima só no bloco de narração; o resto da VSL com trilhas light e clean, porque o programa é tranquilo. Logo do programa no canto, legenda na paleta de cores do programa, estoques de bicarbonato orgânicos e reais, alternando imagem e vídeo."),
("A","JOGOS DE CÂMERA E LOWER THIRD","Lip sync bem feito e naturalidade acima de tudo. Jogos de câmera do talk show: câmera A e B, plano aberto e fechado, a outra reagindo enquanto uma fala. Lower third de apresentação ('Oprah Winfrey, autora de…') ao entrar cada pessoa. O vídeo base tem esses ângulos para usar."),
("A","TRANSIÇÕES DO PROGRAMA","Criar a transição do programa com a logo (eles criaram a deles) e validar antes. Tudo que entra, take, prova ou B-roll, entra e sai por essa transição; isso dá a naturalidade de programa de TV."),
("A","A ENTRADA DA EXPERT E A TARJA DE EXPLICAÇÃO","A expert não aparece até o fim do background, quando é apresentada com palmas. B-roll nunca entra 'do nada': passa pela transição. Layout da explicação: expert no quadradinho e a tarja embaixo como headline ('Agora a Dra. Ania vai explicar como as canetas funcionam no corpo'), tudo na paleta da Drew."),
("A","ANIMAÇÕES COM IA DO MECANISMO","Fazer animações como as da referência (sem copiar igual): GLP-1 e GIP mandando sinal ao cérebro, a frase 'estamos bem, para de comer, começa a queimar', o GLP-1 morrendo, o estômago apagando, a pessoa engordando. Seguir a copy frase a frase (saladas, exercícios sacrificantes) com qualidade alta."),
("A","PÚBLICO 35+ E ESTOQUES DE INVERNO","Todos os estoques, B-rolls e inserts com mulheres acima de 35-40 anos, nunca jovens. A VSL sai entre o Natal e o fim do ano, inverno lá fora: estoques com roupa de inverno; praia só quando a copy falar de praia; pegada fitness quando couber."),
("A","ESTUDOS ROLANDO NA TELA E SETA VERMELHA","Todo estudo entra como se a pessoa rolasse o celular com o dedo até a manchete. No mecanismo: o jardim, as células L criando GLP-1, o intestino ficando verde, o sinal parando de chegar ao cérebro. Camuflar bem a oferta dentro do formato da Drew. Seta vermelha para sinalizar no estudo."),
("A","INGREDIENTES, DPP-4 E AMPK","Ingredientes com estoques orgânicos de TikTok (a senhora asiática cortando gengibre), estudo rolando, animação da enzima DPP-4, GLP-1 e GIP, e a animação do AMPK: com ele desligado a comida vai para a barriga, ativado vai para a energia. Estoques realistas, pegada TikTok."),
("A","TRANSFORMAÇÃO DA OPRAH E CÁPSULA X GOTAS","Na transformação, alternar takes de vídeo e imagem (é um padrão). No laboratório: animação da cápsula sendo degradada no ácido do estômago e das gotas que chegam mais rápido ao intestino, com o estudo."),
("B","DOC: GUIA DE ELEMENTOS DE EDIÇÃO","Começa o passo a passo no doc. Guia de elementos: formato (programa da Drew), logo da Drew no canto o vídeo todo, animação dos nomes (lower third 'Dr. Kathleen Jordan, Chief Medical Officer, Midi Health'), transição de cena de 1 s com a imagem do programa a animar. O vídeo base está em todos os blocos."),
("B","TELÃO E TAKES GERADOS","Apresentação no telão: depoimentos e elementos aparecem no telão do programa, recortado na vertical, e depois ampliam com as laterais nas cores do programa. Takes delas olhando para o telão não existem no vídeo base e precisam ser gerados com máxima perfeição; 90-95% é lip sync, porque o público de emagrecimento sabe quando é IA."),
("B","BACKGROUND: A VALERIE","Duas apresentadoras e a Valerie; a expert só aparece quando entra. Take da Valerie já gerado para animar; palmas e câmera no público recortadas do vídeo original (volta do programa); fotos da Valerie (casamento, o marido que morreu, mais pesada, magra, engordou de novo, antes e depois); falas direcionadas para a câmera."),
("B","ENTRADA DA EXPERT E O TELÃO 'WEIGHT GAIN'","B-rolls gerados da expert, inclusive fazendo a receita dentro do programa da Drew; estilos de câmera; aplausos, a doutora na tela, as meninas e a plateia aplaudindo; segue a copy com estoques e animações. O frame 'weight gain' atrás é o telão a usar: apagar o texto, pessoa em 9:16 no meio, bordas animadas."),
("B","TRECHO MIDIÁTICO (NBC NEWS)","Recortar o trecho exato da NBC News (existe de verdade) e adaptar ao 4:5 com a moldura, seguindo a minutagem e a copy do doc. Estoques de divórcio e de uma senhora fazendo a receita de bicarbonato."),
("B","A DEMONSTRAÇÃO DOS RECIPIENTES (pH)","Referência na montagem 25:13. Gerar na cozinha do programa da Drew, com a Drew e a Dra. Kathleen. Recipiente da esquerda '7 AM', da direita '10 PM'; fitas de pH ficam vermelhas; bicarbonato na esquerda só borbulha, na direita fica esbranquiçado; fita da direita fica verde; 2 blocos de gordura: na esquerda nada, na direita derrete; fecha com 'pH balanceado, alta produção de GLP-1'."),
("B","PRODUTO E O LABORATÓRIO VITAL CORE NATURALS","Os potes de farmácia que não funcionam (gengibre, berberina). Gerar o laboratório Vital Core Naturals (trocar o nome e a logo da referência) com a expert lá dentro; muitos estoques reais de laboratório; a pílula derretendo no estômago e as gotas indo direto ao intestino."),
("B","TRANSFORMAÇÃO DA VALERIE E DEPOIMENTOS NO TELÃO","Antes e depois da Valerie frase a frase, celebridades com antes e depois, e os depoimentos no telão (centralizado com as laterais do layout), com a conversa delas com a mulher do telão. Jogo de câmera telão x tela cheia, letterings, B-rolls de alta qualidade, 35+."),
("B","FINANCIAMENTO E A CAMPANHA 'NEW YEAR, NEW BODY'","O financiamento de 100-200 milhões: a empresa, bandeira, ela com os investidores, a fábrica construída. Logo da campanha 'New Year, New Body' (ano novo, corpo novo) já gerada para usar."),
("B","BIG OFFER: B-ROLLS, GOTAS E NAD+","Big offer padrão com detalhes diferentes. B-rolls novos e orgânicos de TikTok, nada de B-roll morto do ano passado. Gerar muitas mulheres 40+ com 6 potes na mesa da cozinha pingando o produto na boca; antes e depois; NAD+ e flacidez; vídeos, não fotos; efeito de IA na pele; o frasco."),
("B","O COMISSÁRIO DA FDA E A DEMONSTRAÇÃO DOS FRASCOS","Gerar o Dr. Kyle Diamantas (comissário da FDA) falando no púlpito com o RFK e o Dr. Oz, e no laboratório repetindo a demonstração da gordura com líquido: frasco transparente como água (não derrete) x amarelo bem escuro (derrete). Antes e depois de corpo e de rosto."),
("B","DEPOIMENTOS, SENHORAS 60+ E MÉDICOS","Depoimentos gerados em cenários diferentes (cozinha, praia, jantar), pingando as gotas no sofá; a Valerie pingando também. B-rolls de senhoras de 60-70 anos para hipertensão, diabetes e colesterol. Dr. Fung e Dr. Gundry com o produto na mão, sempre com lower third. B-rolls de milhares de pílulas ('é lixo')."),
("B","O QUIZ","Quiz idêntico ao da referência trocando o nome para Balance Melt e a fonte; minutagem no vídeo de referência; a demonstração calculando e os potes aparecendo."),
("B","O APP MIDIBALANCE","O app: agendamentos, médicas disponíveis a qualquer hora, Academy com treinamentos e o Circle (comunidade para antes e depois). Gerar tudo no nosso layout, celular abrindo, Start, Expert Consultations, tela rolando; referência nas minutagens 33:37 a 34:18 do vídeo."),
("B","PERGUNTA NO TELÃO, PITCH E CASHBACK","Pergunta de uma pessoa no telão em tempo real ('5 minutos atrás', curtidas), publicações e Amazon rolando a tela, a expert fazendo isso; a campanha; o pitch com os frascos na bancada dentro do cenário da Drew; recapitulação, 90% de desconto e o cashback."),
("B","CLOSE: COMO COMPRAR, ENTREGA, DEPOIMENTOS E BÔNUS","Passo a passo de compra com o quiz, pagamento e cartão, tudo personalizado em menos de 60 s (referência em 46:16); caixas geradas e entrega na porta; depoimentos com B-rolls e antes e depois; bônus gerados na mesma pegada (Steven Gundry); a call; os potes muito parecidos com os nossos."),
("B","FAQ","FAQ rápido só com a Valerie e a doutora: uma pergunta e a outra responde, se agradecem e termina o programa."),
("C","LEAD 01: REFERÊNCIAS DE EDIÇÃO, EXPERT SÉRIA E TRILHA","A parte mais importante. Ver a lead da referência (o primeiro minuto): como é editada e a trilha. Não gerar a expert sorrindo: ela fala séria, para frente. Trilha mais conspiracional (está no doc). Valerie em cada parte, estoques gerados, depoimentos com antes e depois, mulheres de vestido justo no jantar ou na praia; tudo lip sync, máximo real."),
("C","LEAD 02: REFERÊNCIA DA ALKAMELT E MINI DEMONSTRAÇÃO","Clicar na referência de edição (começo da AlkaMelt) e na trilha e fazer igual. Antes e depois, famosas preparando a receita em casa, depoimento e uma mini demonstração com o Dr. Eric Berg (já gerado): frasco da esquerda não faz nada, o da direita derrete a gordura."),
("C","LEAD 03: A VALERIE E O RITUAL (NÃO É SÓ BICARBONATO)","Valerie Bertinelli como principal (já gerada). Nas receitas, nunca só a caixa e o copo: bicarbonato com gengibre ao lado e um potinho de berberina (parece cúrcuma), para passar que é um ritual, não só bicarbonato."),
("C","A TRILHA DA LEAD (0.9) E ENCERRAMENTO","A trilha exata do doc: tirar a voz, deixar só a melodia e rodar em 0.9 de velocidade (é rápida demais), na lead inteira. Referências de takes no meio da copy. Fechamento: elementos de edição bem encaixados no programa, máxima realidade possível."),
]
assert len(B)==len(anch)==33
starts=anch+[10**12]
pk=sorted(pm.CAP.items())
os.makedirs(f'{W}/frames',exist_ok=True)
for f in os.listdir(f'{W}/frames'): os.remove(f'{W}/frames/{f}')
blocos=[]
for n,(parte,tit,res) in enumerate(B,1):
    a,z=starts[n-1],starts[n]
    ss=[s for s in S if a-50<=s['start']<z-50] if n>1 else [s for s in S if s['start']<z-50]
    minis=[];cur=[]
    for s in ss:
        if cur and s['start']-cur[0]['start']>=90000: minis.append(cur);cur=[]
        cur.append(s)
    if cur: minis.append(cur)
    if len(minis)>1 and minis[-1][-1]['end']-minis[-1][0]['start']<15000: last=minis.pop(); minis[-1].extend(last)
    mb=[]
    for m in minis:
        paras=[];cp=[]
        for s in m:
            if cp and s['start']-cp[0]['start']>=30000: paras.append(cp);cp=[]
            cp.append(s)
        if cp: paras.append(cp)
        mb.append({"inicio":ts(m[0]['start']),"fim":ts(m[-1]['end']),"_a":m[0]['start']//1000,"_z":m[-1]['end']//1000,"prints":[],
                   "paras":[{"ts":ts(p[0]['start']),"texto":' '.join(x['text'] for x in p)} for p in paras]})
    blocos.append({"n":n,"parte":parte,"titulo":tit,"resumo":res,"inicio":mb[0]['inicio'],"fim":mb[-1]['fim'],"mini":mb,"_a":a//1000,"_z":(z//1000 if z<10**12 else 10**9)})
allm=[(b['n'],m) for b in blocos for m in b['mini']]
for sec,leg in pk:
    b=next(b for b in blocos if b['_a']<=sec<b['_z']) if sec>=blocos[0]['_a'] else blocos[0]
    ms=b['mini']; m=next((m for m in ms if m['_a']<=sec<=m['_z']),None)
    if m is None: m=[x for x in ms if x['_a']<=sec][-1] if any(x['_a']<=sec for x in ms) else ms[0]
    slug=re.sub(r'[^a-z0-9]+','_',re.sub(r'[̀-ͯ]','',__import__('unicodedata').normalize('NFD',leg.split(':')[0].split('(')[0].lower())))[:40].strip('_') or 'tela'
    fn=f"b{b['n']:02d}_{slug}_{sec//3600:02d}-{(sec%3600)//60:02d}-{sec%60:02d}.jpg"
    Image.open(f'{W}/hires/{sec:05d}.jpg').convert('RGB').save(f'{W}/frames/{fn}',quality=82)
    m['prints'].append({"ts":ts(sec*1000),"legenda":leg,"arquivo":fn})
for b in blocos:
    for k in ('_a','_z'): b.pop(k)
    for m in b['mini']: m.pop('_a'); m.pop('_z')
doc={"titulo":"DIREÇÃO DE EDIÇÃO — VSL BALANCE MELT (Loom do Marcos) — Índice clicável + Transcrição com minutagens + Prints",
 "fonte":"Fonte: Loom 'Direção de edição da VSL Balance Melt' (52:24, gravação de tela 1920x1022). Transcrição em português (AssemblyAI). Fala única do Marcos, sem marcação de personagens. Na tela: a VSL escalada de referência (AlkaMelt, no formato 'Today with Jenna & Sheinelle') aberta no player e o Google Doc 'BF-VSL Copy V2.4C — The $1 Alkaline Ritual — BalanceMelt' com as referências visuais por bloco.",
 "nota":"Como usar: o ÍNDICE abaixo tem um link para cada bloco (clique no título). Os blocos estão em 3 partes: A) a direção geral da edição (80/20) mostrada na VSL de referência; B) o passo a passo no doc da copy, bloco a bloco da VSL; C) as leads. Cada bloco traz o resumo do que eu falo, os prints da tela com minutagem e a transcrição com [m:ss] do Loom. Prints nomeados bNN_descricao_HH-MM-SS.jpg na pasta frames/.",
 "correcoes":"Correções de transcrição: 'Lidia/Lidy' → lead; 'Law of Attraction/Law Eternity' → lower third; 'Caitlin Jordan' → Kathleen Jordan; 'Valérie Benchinelli/Bescinelli' → Valerie Bertinelli; 'Xpechi/Expos' → expert; 'Dru/Drupal/drill' → Drew; 'Diana Chenelli/Chanelle' → Jenna & Sheinelle / Sheinelle; 'bureaus' → B-rolls; 'Balas Melt' → Balance Melt; 'LP1/GMP1' → GLP-1; 'jipe' → GIP; 'MPK' → AMPK; 'big off' → big offer; 'alcoolização' → alcalinização; 'ali de 1/2, linha de 3' → lead 1/2/3; 'Mid Balance App' → MidiBalance App; 'comissário da FJ' → comissário da FDA; 'Diamantas' → Dr. Kyle Diamantas (nome do doc); 'Dr. Fang' → Dr. Fung; 'transformação da vómito' → transformação da Valerie (seção mostrada na tela). 'Sunny' é a Sunny Anderson (coapresentadora no doc).",
 "partes":[{"id":"A","titulo":"PARTE A — DIREÇÃO GERAL DA EDIÇÃO (80/20), NA VSL DE REFERÊNCIA","descricao":"0:01 → 21:03. O que tem que estar na VSL inteira, mostrado em cima da VSL escalada (AlkaMelt no formato Today/Jenna & Sheinelle)."},
           {"id":"B","titulo":"PARTE B — PASSO A PASSO NO DOC DA COPY, BLOCO A BLOCO DA VSL","descricao":"21:03 → 47:12. Os elementos de edição e cada bloco da VSL Balance Melt no Google Doc, do background ao FAQ."},
           {"id":"C","titulo":"PARTE C — AS LEADS","descricao":"47:12 → 52:24. Leads 01, 02 e 03, referências de edição e a trilha."}],
 "frames_dir":f"{W}/frames","img_width_in":4.3,"blocos":blocos}
json.dump(doc,open(f'{W}/doc.json','w'),ensure_ascii=False,indent=1)
print(len(blocos),'blocos',sum(len(b['mini']) for b in blocos),'minis',sum(len(m['prints']) for b in blocos for m in b['mini']),'prints')
for b in blocos: print(b['n'],b['inicio'],b['fim'],len(b['mini']),sum(len(m['prints']) for m in b['mini']),b['titulo'][:50])
