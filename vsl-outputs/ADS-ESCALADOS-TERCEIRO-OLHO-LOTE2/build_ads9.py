import json, re, importlib.util
from PIL import Image
CH=json.load(open('VSL-Pipeline-ADS9/chunks.json'))
def ts(ms): s=ms//1000; return f"{s//60}:{s%60:02d}"
spec=importlib.util.spec_from_file_location('b8','build_ads8b.py')
src=open('build_ads8b.py').read(); ns={}
exec(src.split('HOOK1=')[0].split('MID=',1)[0]+'MID='+src.split('MID=',1)[1].split('HOOK1=')[0],ns)
MID=ns['MID']
HOOK3="A maioria das pessoas ainda não sabe disso, mas todas precisam descalcificar a glândula pineal rápido. Porque, se a sua glândula pineal não estiver calcificada, meu amigo, você não faz ideia do que é capaz. Está na hora de todo americano despertar o seu terceiro olho. Enquanto o Vaticano tenta me silenciar, eu vou mostrar pela última vez este truque bíblico com os dedos que desperta esta estrutura do cérebro em poucos segundos."
PT3=[HOOK3]+MID
PT4=["Gente, vocês viram este clipe de vídeo banido? O Gates invadiu a entrevista deste neurocientista logo depois que ele começou a falar mais do que devia sobre o protocolo secreto de ativação do terceiro olho.",
 "Hoje eu vou cuspir na cara deste bilionário e revelar todas as ameaças que venho recebendo desde que vazei o ritual antigo de 15 segundos que ele e pessoas poderosas num círculo usavam para ativar o terceiro olho em segundos.",
 "Que ritual é esse?",
 "Este ritual está em manuscritos judaicos sagrados com mais de 3.000 anos. Ele ativa o terceiro olho, que a ciência chama de glândula pineal. E este homem descobriu que ele podia despertar habilidades quase sobrenaturais. Coisas como manifestação acelerada, intuição agressiva, cura instantânea e até clarividência.",
 "E como este bilionário teve acesso a isso?",
 "Este ritual vem passando de mão em mão em círculos fechados há décadas. Os Rockefeller, os Rothschild, magnatas e bilionários, todos usam este mesmo ritual religiosamente todo dia antes de dormir. Eu descobri isso por acaso numa viagem a Israel, e um rabino me ensinou cada passo deste ritual. Foi com ele que eu conquistei fama, riqueza, e ajudei mais de 77.000 pessoas a destravar este olho interior. Quando isso começou a viralizar, eu passei a ser seguido, insultado, ameaçado, e até perdi as minhas contas nas redes sociais. A elite não quer mais pessoas despertas. Por isso tentam me silenciar. Mas chega. Estou deixando um vídeo curto no botão Saiba Mais abaixo mostrando como qualquer homem ou mulher pode ativar o terceiro olho em 15 segundos com este ritual.",
 "Esta apresentação está disponível de graça só pelas próximas 2 horas. É só clicar no botão abaixo e ver do que você é realmente capaz. Este vídeo alcançou mais de 900.000 pessoas na última semana, mas foi derrubado 5 vezes depois que a elite pressionou as plataformas de vídeo para fazê-lo desaparecer. Se você está assistindo a este vídeo, é porque o seu terceiro olho está fechado, e o jeito que as pessoas mais ricas do universo o abrem é fazendo este ritual antigo de 15 segundos que eu vou ensinar neste vídeo. Então clique agora no botão Saiba Mais abaixo e aprenda a ativar o seu terceiro olho agora."]
P3=[(0,"split_dispenza_lettering","Abertura: tela dividida, em cima um vídeo do Joe Dispenza com modelo de cérebro e o lettering vermelho 'JOE DISPENZA REVEALED THE FASTEST WAY TO OPEN THE THIRD EYE.', embaixo o apresentador; 'most people still'"),
 (2,"ilustracao_anatomica_decalcify","Ilustração anatômica antiga do cérebro (em cima); 'need to decalcify'"),
 (4,"pineal_brilhando_because","Animação da pineal brilhando em azul; 'because if your pineal gland isn't calcified'"),
 (7,"mulher_cristais_capable","Mulher com as mãos na cabeça e cristais na mesa; 'have no idea… what you're capable'"),
 (9,"apresentador_its_time","Apresentador no podcast; 'it's time for every American to awaken their third'"),
 (12,"vaticano_aereo","Vista aérea da Praça de São Pedro; 'while the Vatican tries to silence'"),
 (15,"apresentador_for_the_last","Apresentador; 'I'm gonna show… for the last'"),
 (17,"cerebro_raio_x","Cérebro em raio X; 'that awakens this brain structure… few seconds'"),
 (20,"entrevistador_why_has_this","Entrevistador (cabelo cacheado, microfone 'F'); 'why has this… public'"),
 (24,"apresentador_manuscrito_dourado","Apresentador com manuscrito dourado; 'described in sacred… that are more'"),
 (27,"ressonancia_cerebro","Ressonância do cérebro; 'it awakens this'"),
 (30,"pineal_pinha","Pineal como pinha; 'call the pineal… and ancient civilizations'"),
 (35,"fonte_vaticano_building","Fonte do Pátio da Pinha; 'while building a four meter statue'"),
 (37,"pinha_to_symbolize","Pinha de bronze; 'to symbolize this'"),
 (39,"entrevistador_never_heard","Entrevistador; 'gland… about this at school or on'"),
 (44,"apresentador_the_gland","Apresentador; 'a coincidence that… the gland responsible for the'"),
 (52,"rosto_azul_terceiro_olho","Rosto azul com o terceiro olho; 'it's because your… closed and locked'"),
 (55,"apresentador_impossible","Apresentador; 'impossible things become possible'"),
 (57,"meditacao_cachoeira","Mulher meditando diante de cachoeira; 'healing intuition manifestation'"),
 (63,"apresentador_only_1_percent","Apresentador; 'Only 1% of people have this inner eye open'"),
 (66,"predios_bancos","Prédios de bancos; 'ones who control… the media… economy'"),
 (70,"entrevistador_how_activate","Entrevistador; 'do you activate'"),
 (72,"split_mulher_dedos_testa","Tela dividida: apresentador e mulher com a mão na testa; 'perform this biblical'"),
 (73,"mulher_olhos_fechados","Mulher de olhos fechados com dedos na testa; 'trick… and your third'"),
 (75,"homem_careca_dedos","Homem careca pressionando o ponto entre as sobrancelhas; 'eye will open… center of your'"),
 (77,"arquivo_estantes_leaked","Corredor de estantes de arquivo; 'this was leaked in the Vatican… Secret Archives exhibition in 2019'"),
 (82,"apresentador_77000","Apresentador; 'more than 77,000 people have already'"),
 (86,"homem_azul_frasco","Homem de camisa azul com frasco âmbar e dedos na testa; 'a video showing every step'"),
 (89,"apresentador_short_video","Apresentador; 'this short video is available through the learn more button below'"),
 (92,"apresentador_97_seta","Apresentador com seta amarela; 'I charge $97 for each viewing'"),
 (101,"apresentador_free_hours","Apresentador; 'video free for… hours'"),
 (104,"apresentador_deleted","Apresentador; 'deleted this content… more than five… last week'"),
 (107,"pinha_under_an_order","Pinha do Vaticano; 'under an order… claiming unauthorized knowledge'"),
 (111,"apresentador_permanent","Apresentador; 'and the next… permanent'"),
 (115,"apresentador_click_learn_more","Apresentador com seta; 'and click the… below now'"),
 (122,"apresentador_15_seconds","Apresentador; 'takes 15 seconds… eye to awaken' (CTA final)")]
P4=[(0,"ancora_clipe_banido","Abertura: âncora de telejornal (terno escuro) em cima e, embaixo, o 'clipe banido' de uma entrevista num estúdio com plantas; 'guys did you… video clip'"),
 (2,"ancora_gates_crashed","Âncora; 'Gates crashed this… neuroscientist interview'"),
 (5,"clipe_homem_invadindo","Clipe: homem de terno caminhando até o entrevistado; 'started talking… should have'"),
 (7,"clipe_homem_agarra_entrevistado","Clipe: o homem agarra o entrevistado na cadeira; 'about the secret'"),
 (8,"ancora_3rd_eye_activation","Âncora; '3rd Eye activation'"),
 (10,"neurocientista_today_im_gonna","Neurocientista (avatar, camiseta cinza, podcast com planta); 'today I'm gonna… billionaire's face'"),
 (13,"neurocientista_the_threats","Neurocientista; 'the threats I've'"),
 (15,"homem_azul_frasco_palco","Homem de camisa azul no palco com frasco âmbar; 'ever since I… the 15 second'"),
 (16,"homem_azul_dedos_testa","Homem de camisa azul com dedos na testa; 'the 15 second ancient ritual that'"),
 (19,"neurocientista_in_a_circle","Neurocientista gesticulando; 'and powerful people in a circle used to activate'"),
 (22,"entrevistador_what_ritual","Entrevistador (cabelo escuro, camisa preta); 'in seconds… what ritual is that?'"),
 (25,"livro_estrela_davi","Livro antigo com estrela de Davi e pedra azul; 'Jewish manuscripts that… 3,000 years old'"),
 (28,"livro_olho_dourado","Capa dourada com olho e lua; 'it activates the'"),
 (30,"escultura_pineal_caneta","Escultura branca com caneta apontando; 'which science calls the pineal gland'"),
 (33,"neurocientista_this_man","Neurocientista; 'and this man discovered that it could awaken'"),
 (35,"neurocientista_supernatural","Neurocientista; 'almost supernatural abilities'"),
 (38,"meditacao_olho_mandala","Homem meditando com olho em mandala roxa; 'things like accelerated manifestation'"),
 (40,"meditacao_aggressive_intuition","Mesmo plano; 'aggressive intuition'"),
 (42,"rosto_careca_olhos_roxos","Rosto careca com olhos roxos e terceiro olho; 'instant healing and… even clairvoyance'"),
 (44,"entrevistador_how_did","Entrevistador; 'and how did this billionaire get access to this'"),
 (48,"neurocientista_hand_to_hand","Neurocientista; 'hand to hand in closed circles'"),
 (52,"rockefellers_pb","Foto antiga em P&B de homens de cartola; 'the Rockefellers'"),
 (53,"rothschilds_baile","Baile surrealista com máscara dourada; 'Rothschilds'"),
 (55,"baile_they_all_use","Mesa do baile com taças e lábios vermelhos; 'tycoons and billionaires… they all use'"),
 (57,"baile_same_ritual","Convidada do baile com chapéu de flores; 'the same ritual… religiously'"),
 (61,"neurocientista_israel","Neurocientista; 'by accident on… Israel'"),
 (63,"rabino_dedo_testa","Rabino de chapéu preto e barba branca com o dedo na testa; 'and a rabbi… step of this'"),
 (66,"neurocientista_fame_wealth","Neurocientista; 'him that I… achieved fame, wealth'"),
 (71,"homem_barba_dedos_testa","Homem de barba com os dedos na testa; 'more than 77,000 people unlock this'"),
 (73,"mulher_dedo_testa","Mulher com o dedo na testa; 'when this started'"),
 (76,"neurocientista_followed_insulted","Neurocientista; 'followed, insulted… threatened and I… social media accounts'"),
 (80,"jantar_elite","Jantar de gala escuro; 'the elite doesn't… want more awakened'"),
 (83,"neurocientista_silence_enough","Neurocientista; 'try to silence… enough'"),
 (86,"homem_oleo_maos","Homem pingando óleo nas mãos; 'the learn more… below showing how'"),
 (88,"homem_esfregando_maos_seta","Homem esfregando as mãos com seta amarela; 'any man or woman can activate in 15'"),
 (91,"homem_dedos_testa_seta","Homem com os dedos nas têmporas; 'seconds with this… this presentation is'"),
 (93,"neurocientista_available_free","Neurocientista; 'available for free… two hours only'"),
 (98,"neurocientista_this_video_reached","Neurocientista; 'this video reached'"),
 (99,"homem_negro_dedos_900000","Homem com os dedos na testa; 'more than 900,000… last week'"),
 (102,"video_unavailable","Tela 'Video unavailable — This content isn't available'; 'taken down five times'"),
 (104,"neurocientista_pressured","Neurocientista; 'pressured video platforms… disappear'"),
 (108,"neurocientista_third_eye_closed","Neurocientista com gesto de mão; 'it's because your third eye is closed'"),
 (114,"neurocientista_15_second","Neurocientista; 'this 15 second ancient ritual that'"),
 (119,"neurocientista_learn_more_seta","Neurocientista com seta amarela; 'learn more button below now'"),
 (122,"neurocientista_third_eye_now","Neurocientista; 'to activate your third eye now' (CTA final)")]
ADS=[(1,"Q03","AD 01 — AD ESCALADO NOVO 02 (2:04) — 'Joe Dispenza revelou o jeito mais rápido de abrir o terceiro olho': descalcificar a pineal + o mesmo corpo do Vaticano",PT3,P3),
     (2,"Q04","AD 02 — AD ESCALADO NOVO (2:03) — O clipe banido: Gates invade a entrevista do neurocientista que vazou o ritual de 15 segundos",PT4,P4)]
blocos=[]; falantes=[]
for n,key,tit,pt,picks in ADS:
    C=CH[key]; assert len(C)==len(pt),(key,len(C),len(pt))
    falas=[]
    for c,p in zip(C,pt):
        falas.append({"falante":c['spk'],"ts":ts(c['start']),"en":c['en'],"pt":p})
        if c['spk'] not in falantes: falantes.append(c['spk'])
    prints=[]
    for s,sl,l in picks:
        assert re.fullmatch(r'[a-z0-9_]+',sl),sl
        arq=f"ad{n:02d}_{sl}_00-{s//60:02d}-{s%60:02d}.jpg"
        Image.open(f'VSL-Pipeline-{key}/full/{s:05d}.jpg').convert('RGB').save(f'VSL-Pipeline-ADS9/frames/{arq}','JPEG',quality=88)
        prints.append({"ts":ts(s*1000),"legenda":l,"arquivo":arq})
    blocos.append({"n":n,"titulo":tit,"inicio":"0:00","fim":ts(C[-1]['end']),"falas":falas,"prints":prints})
doc={"titulo":"ADS ESCALADOS — Terceiro olho (lote 2, 2 anúncios) — Transcrição EN + Tradução PT-BR + Prints",
 "fonte":"Fonte: 2 vídeos do Drive ('AD ESCALADO NOVO 02 (1).mp4' e 'AD ESCALADO NOVO (1).mp4'), verticais 9:16, cerca de 2:03 cada. Transcrição: AssemblyAI (speaker labels), falantes conferidos pelos frames. Tradução fiel: nomes, valores e referências mantidos como falados. AD 01: mesmo corpo do lote anterior (apresentador de camisa polo preta e entrevistador de cabelo cacheado, Vaticano, Pinha, 77.000 pessoas, $97 grátis por 2 horas) com um gancho novo de 8 s: 'todos precisam descalcificar a pineal' sobre tela dividida com o lettering 'JOE DISPENZA REVEALED THE FASTEST WAY TO OPEN THE THIRD EYE.'. AD 02: roteiro diferente, formato 'clipe banido': um âncora de telejornal apresenta o vídeo em que 'o Gates' invade a entrevista de um neurocientista; depois o neurocientista (avatar, camiseta cinza, podcast com planta ao fundo; aparenta ser o mesmo rosto do Joe Dispenza do AD 01) responde a um entrevistador de cabelo escuro: manuscritos judaicos de 3.000 anos, Rockefeller e Rothschild, o rabino em Israel, 77.000 pessoas, 900.000 alcançados, derrubado 5 vezes.",
 "nota_prints":"Minutagens: cada trecho traz o [m:ss] em que começa. Prints: frames dos momentos em que muda a cena, o lettering ou aparece o B-roll, com legenda descrevendo a imagem e o texto queimado no vídeo, nomeados adNN_descricao_HH-MM-SS.jpg na pasta frames/. Correções de ASR: no AD 02 removidos os 'um/uh' de 1:05 ('achieved fame, wealth, and, um, I helped, uh, more than 77,000'); 'he and powerful people in a circle' mantido como falado (legenda 'in a circle').",
 "falantes":falantes,"blocos":blocos}
json.dump(doc,open('VSL-Pipeline-ADS9/doc.json','w'),ensure_ascii=False,indent=1)
print(len(blocos),'ads',sum(len(b['falas']) for b in blocos),'trechos',sum(len(b['prints']) for b in blocos),'prints')
for bl in blocos:
    for f in bl['falas']:
        r=len(f['pt'])/max(1,len(f['en']))
        if r<0.85 or r>1.45: print('ratio',bl['n'],f['ts'],round(r,2),f['en'][:40])
