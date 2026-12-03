import json, re
from PIL import Image
CH=json.load(open('VSL-Pipeline-ADS8/chunks.json'))
def ts(ms): s=ms//1000; return f"{s//60}:{s%60:02d}"
MID=["Por que isso nunca foi divulgado?",
 "Este ritual está descrito em manuscritos sagrados com mais de 3.000 anos. Ele desperta esta glândula, que os cientistas chamam de pineal e as civilizações antigas chamavam de terceiro olho. O Vaticano escondeu isso todo esse tempo enquanto construía uma estátua de 4 metros para simbolizar esta glândula.",
 "Eu nunca ouvi falar disso na escola nem na televisão.",
 "E não é coincidência demais que a glândula responsável pelas habilidades espirituais mais fortes seja justamente aquela que você nunca foi ensinado a despertar? Se você fecha os olhos e vê só escuridão, é porque o seu olho interior está fechado e travado. Quando ele está aberto, coisas impossíveis se tornam possíveis, e uma energia de intuição de cura, manifestação e lei da atração começa a tomar conta de você automaticamente. Só 1% das pessoas tem este olho interior aberto. São elas que controlam os bancos, a mídia, a economia e a maioria de nós.",
 "E como se ativa este olho?",
 "Tudo o que você precisa fazer é este truque bíblico com os dedos, e o seu terceiro olho vai se abrir bem no centro do seu crânio. Isso vazou na exposição dos Arquivos Secretos do Vaticano em 2019. Mais de 77.000 pessoas já despertaram com ele depois que eu soltei um vídeo mostrando cada passo deste truque. Este vídeo curto está disponível no botão Saiba Mais abaixo. Eu cobro $97 por cada visualização, mas agora, depois que milhares de pessoas doaram parte das quantias inesperadas de dinheiro que receberam depois de ativar o terceiro olho com este truque, estou liberando este vídeo de graça pelas próximas 2 horas. As plataformas de vídeo apagaram este conteúdo mais de 5 vezes na última semana, sob uma ordem ligada ao Vaticano, alegando conhecimento não autorizado.",
 "E a próxima remoção pode ser permanente. Por isso eu te aconselho a parar o que estiver fazendo e clicar agora no botão Saiba Mais abaixo para assistir a este vídeo antes que ele desapareça. Eles não querem que você descubra, mas leva só 15 segundos para o seu terceiro olho despertar."]
HOOK1="O Vaticano está silenciando qualquer um que tente mostrar este ritual do Rei Salomão que ativa o terceiro olho instantaneamente, mas hoje eu vou mostrar mesmo assim. Está na hora de todo americano despertar o seu terceiro olho. Enquanto o Vaticano tenta me silenciar, eu vou mostrar pela última vez este truque bíblico com os dedos que desperta esta estrutura do cérebro em poucos segundos."
HOOK2="Este truque bíblico vazou recentemente dos Arquivos Secretos do Vaticano, e é capaz de abrir o terceiro olho de qualquer pessoa em até 2 minutos. Está na hora de todo americano despertar o seu terceiro olho. Enquanto o Vaticano tenta me silenciar, eu vou mostrar pela última vez este truque bíblico com os dedos que desperta esta estrutura do cérebro em poucos segundos."
P1=[(0,"split_apresentador_homem_oculos","Abertura (gancho do AD 01): tela dividida, apresentador (camisa polo preta) em cima e homem de óculos com a mão no queixo embaixo; legenda 'the Vatican is'"),
 (1,"apresentador_flare_silencing","Apresentador com flare de luz; 'silencing anyone who'"),
 (2,"relevo_assirio_maos","Relevo assírio com as mãos (sobre o homem de óculos); 'silencing anyone who… this'"),
 (4,"pinha_vaticano_king_solomon","A pinha gigante do Vaticano (Pigna); 'King Solomon's ritual that activates the third eye instantly'"),
 (7,"corte_cerebro_gonna_show","Corte do cérebro em escala de cinza; 'gonna show it'"),
 (8,"apresentador_podcast_its_time","Apresentador no podcast (fundo laranja, microfone); 'it's time for every American to awaken their third…'"),
 (11,"vaticano_aereo","Vista aérea da Praça de São Pedro; 'while the Vatican tries to silence me'"),
 (14,"apresentador_biblical_trick","Apresentador; 'for the last… this biblical trick'"),
 (16,"cerebro_raio_x_fingers","Cérebro em raio X girando; 'with the fingers that awakens this…'"),
 (19,"entrevistador_why_has_this","Entrevistador (cabelo cacheado, microfone com logo 'F'); 'why has this never been made public?'"),
 (23,"apresentador_livro_sagrado","Apresentador com B-roll de livro antigo com estrela; 'described in sacred…'"),
 (24,"apresentador_manuscrito_dourado","Apresentador com manuscrito dourado; 'that are more than 3,000 years'"),
 (26,"ressonancia_cerebro_awakens","Ressonância do cérebro; 'it awakens this'"),
 (29,"pineal_pinha_scientists","Pineal ilustrada como pinha no cérebro; 'call the pineal'"),
 (31,"pineal_civilizations","Pineal entre células; 'and ancient civilizations… called the third'"),
 (34,"fonte_vaticano_this_time","Fonte do Pátio da Pinha; 'this time'"),
 (36,"pinha_four_meter_statue","Pinha de bronze no Vaticano; 'four meter statue… gland'"),
 (38,"entrevistador_never_heard","Entrevistador; 'I've never heard… school or on television'"),
 (42,"apresentador_coincidence","Apresentador; 'too much of… a coincidence that the gland'"),
 (46,"apresentador_spiritual_abilities","Apresentador; 'strongest spiritual abilities'"),
 (51,"rosto_azul_olho_interior","Rosto azul com o terceiro olho brilhando; 'inner eye is closed and locked'"),
 (53,"terceiro_olho_vortex","Terceiro olho em vórtice roxo; 'closed and locked'"),
 (55,"apresentador_impossible_things","Apresentador; 'impossible things become possible'"),
 (57,"meditacao_cachoeira","Mulher meditando diante de cachoeira; 'intuition manifestation and law of…'"),
 (62,"apresentador_only_1_percent","Apresentador; 'Only 1% of people have this inner eye open'"),
 (65,"predios_bancos","Prédios espelhados de bancos; 'ones who control… the banks… economy'"),
 (69,"entrevistador_how_this_eye","Entrevistador; 'and how… this eye'"),
 (71,"split_mulher_dedos_testa","Tela dividida: apresentador e mulher com os dedos na testa; 'all you have to do is'"),
 (72,"mulher_olhos_fechados_fingers","Mulher de olhos fechados com dedos na testa; 'perform this biblical… with your fingers'"),
 (74,"homem_careca_dedos_nariz","Homem careca pressionando o ponto entre as sobrancelhas; 'eye will open… center of your'"),
 (76,"arquivo_estantes_leaked","Corredor de estantes de arquivo; 'this was leaked in the Vatican Secret Archives exhibition'"),
 (81,"apresentador_in_2019","Apresentador; 'in 2019'"),
 (82,"apresentador_77000","Apresentador; 'more than 77,000 people have already awakened with it'"),
 (85,"homem_azul_frasco_testa","Homem de camisa azul com frasco âmbar e dedos na testa; 'after I released… showing every step of this trick'"),
 (88,"apresentador_short_video","Apresentador; 'this short video… through the learn more button below'"),
 (91,"apresentador_97_seta","Apresentador com seta amarela para baixo; 'I charge $97 for each viewing'"),
 (100,"apresentador_free_two_hours","Apresentador com seta; 'video free for the next two'"),
 (103,"apresentador_deleted_content","Apresentador; 'video platforms have deleted this content more than five times'"),
 (106,"pinha_under_an_order","Pinha do Vaticano; 'under an order… Vatican… claiming unauthorized knowledge'"),
 (110,"apresentador_removal_permanent","Apresentador; 'removal could be' (permanent)"),
 (114,"apresentador_learn_more_seta","Apresentador com seta amarela; 'and click the learn more button'"),
 (118,"apresentador_disappears","Apresentador; 'disappears'"),
 (121,"apresentador_15_seconds","Apresentador; 'takes 15 seconds for your third' (CTA final)")]
P2=[(0,"rabino_triangulo_dedos","Abertura (gancho do AD 02): homem de barba branca e chapéu fazendo um triângulo com os dedos diante de caracteres hebraicos, apresentador no canto; 'this biblical trick'"),
 (2,"rabino_vatican_secret","Mesmo plano, estátuas e ouro ao fundo; 'the Vatican secret… archives'"),
 (5,"olho_cosmico_capable","Olho cósmico gigante com raio de luz (apresentador no canto); 'capable of opening… anyone's third eye'"),
 (7,"olho_cosmico_in_up_to","Olho cósmico; 'in up to' (2 minutes)"),
 (8,"flash_branco","Flash branco de transição"),
 (9,"apresentador_every_american","Apresentador no podcast; 'every American to'"),
 (11,"vaticano_aereo","Vista aérea da Praça de São Pedro; 'while the Vatican'"),
 (13,"vaticano_zoom_silence","Zoom borrado no Vaticano; 'tries to silence'"),
 (14,"apresentador_gonna_show","Apresentador; 'I'm gonna show… this biblical trick'"),
 (17,"cerebro_raio_x_fingers","Cérebro em raio X; 'with the fingers that awakens this'"),
 (20,"entrevistador_why_has_this","Entrevistador (cabelo cacheado, microfone 'F'); 'why has this never been made'"),
 (23,"apresentador_livro_sagrado","Apresentador com livro antigo; 'described in sacred'"),
 (24,"apresentador_manuscrito_dourado","Apresentador com manuscrito dourado; 'manuscripts… than 3,000 years'"),
 (27,"ressonancia_cerebro","Ressonância do cérebro; 'it awakens this'"),
 (29,"pineal_pinha","Pineal como pinha; 'call the pineal'"),
 (32,"pineal_called_the_third","Pineal entre células; 'called the third'"),
 (35,"fonte_vaticano_building","Fonte do Pátio da Pinha; 'while building a… four meter statue'"),
 (37,"pinha_to_symbolize","Pinha de bronze; 'to symbolize this'"),
 (38,"entrevistador_never_heard","Entrevistador; 'I've never heard about this at…'"),
 (40,"entrevistador_television_glitch","Entrevistador com transição; 'television'"),
 (42,"apresentador_coincidence","Apresentador; 'a coincidence that… the gland'"),
 (45,"apresentador_spiritual_abilities","Apresentador; 'strongest spiritual abilities'"),
 (51,"rosto_azul_darkness","Rosto azul com o terceiro olho; 'see only darkness… inner eye is'"),
 (53,"terceiro_olho_vortex","Terceiro olho em vórtice; 'closed and locked'"),
 (55,"apresentador_impossible_things","Apresentador; 'impossible things become'"),
 (57,"meditacao_cachoeira","Mulher meditando diante de cachoeira; 'intuition manifestation and law of'"),
 (62,"apresentador_automatically","Apresentador; 'automatically'"),
 (65,"predios_bancos","Prédios de bancos; 'they are the… the banks… the media'"),
 (69,"entrevistador_how_this_eye","Entrevistador; 'us and how… this eye'"),
 (71,"split_mulher_dedos_testa","Tela dividida: apresentador e mulher com a mão na testa; 'all you have… perform this biblical'"),
 (73,"mulher_olhos_fechados_fingers","Mulher de olhos fechados; 'with your fingers'"),
 (74,"homem_careca_dedos_nariz","Homem careca pressionando o ponto entre as sobrancelhas; 'and your third… right in the'"),
 (76,"arquivo_estantes_skull","Corredor de estantes de arquivo; 'skull… this was leaked in the Vatican Secret Archives exhibition'"),
 (81,"arquivo_in_2019","Estantes; 'in 2019'"),
 (82,"apresentador_77000","Apresentador; 'more than 77,000… awakened with it'"),
 (85,"homem_azul_frasco_testa","Homem de camisa azul com frasco âmbar e dedos na testa; 'after I released… showing every step of this trick'"),
 (88,"apresentador_short_video","Apresentador; 'this short video is available… more button below'"),
 (91,"apresentador_97_seta","Apresentador com seta amarela; 'I charge $97'"),
 (102,"apresentador_video_platforms","Apresentador; 'video platforms have deleted this content'"),
 (106,"pinha_under_an_order","Pinha do Vaticano; 'under an order linked to the… claiming unauthorized knowledge'"),
 (111,"apresentador_permanent","Apresentador; 'permanent'"),
 (115,"apresentador_learn_more_seta","Apresentador com seta; 'learn more button below now'"),
 (119,"apresentador_they_dont_want","Apresentador; 'they don't want'"),
 (123,"tela_preta_eye_to_awaken","Tela preta final; 'eye to awaken'")]
ADS=[(1,"Q01","AD 01 — AD ESCALADO 05 (2:03) — Ritual do Rei Salomão: o Vaticano silencia quem mostra o truque bíblico que abre o terceiro olho",HOOK1,P1),
     (2,"Q02","AD 02 — AD ESCALADO NOVO 03 (2:04) — O truque bíblico vazado dos Arquivos Secretos do Vaticano que abre o terceiro olho em até 2 minutos",HOOK2,P2)]
blocos=[]; falantes=[]
for n,key,tit,hook,picks in ADS:
    C=CH[key]; pt=[hook]+MID; assert len(C)==len(pt),(key,len(C),len(pt))
    falas=[]
    for c,p in zip(C,pt):
        falas.append({"falante":c['spk'],"ts":ts(c['start']),"en":c['en'],"pt":p})
        if c['spk'] not in falantes: falantes.append(c['spk'])
    prints=[]
    for s,sl,l in picks:
        assert re.fullmatch(r'[a-z0-9_]+',sl),sl
        arq=f"ad{n:02d}_{sl}_00-{s//60:02d}-{s%60:02d}.jpg"
        Image.open(f'VSL-Pipeline-{key}/full/{s:05d}.jpg').convert('RGB').save(f'VSL-Pipeline-ADS8/frames/{arq}','JPEG',quality=88)
        prints.append({"ts":ts(s*1000),"legenda":l,"arquivo":arq})
    blocos.append({"n":n,"titulo":tit,"inicio":"0:00","fim":ts(C[-1]['end']),"falas":falas,"prints":prints})
doc={"titulo":"ADS ESCALADOS — Terceiro olho / Vaticano (2 anúncios) — Transcrição EN + Tradução PT-BR + Prints",
 "fonte":"Fonte: pasta do Drive com 2 vídeos ('AD ESCALADO 05.mp4' e 'AD ESCALADO NOVO 03 (1).mp4'), verticais 9:16, cerca de 2:03 cada. Transcrição: AssemblyAI (speaker labels), falantes conferidos pelos frames. Tradução fiel: nomes, valores em dólares e referências mantidos como falados. Formato: corte de podcast com um apresentador mais velho (avatar, camisa polo preta, fundo laranja) e um entrevistador de cabelo cacheado (microfone com logo 'F'), legendas amarelas palavra a palavra e B-rolls (Vaticano, a Pinha de bronze, ressonância do cérebro, pineal como pinha, pessoas fazendo o truque com os dedos na testa). Os dois ads têm o MESMO corpo a partir de ~0:08; só muda o gancho: AD 01 abre com 'o Vaticano está silenciando…' (ritual do Rei Salomão, 'instantaneamente') e tela dividida com um homem de óculos reagindo; AD 02 abre com 'este truque bíblico vazou dos Arquivos Secretos do Vaticano… em até 2 minutos', com um rabino fazendo um triângulo com os dedos e um olho cósmico gigante.",
 "nota_prints":"Minutagens: cada trecho traz o [m:ss] em que começa. Prints: frames dos momentos em que muda a cena, o lettering ou aparece o B-roll, com legenda descrevendo a imagem e o texto queimado no vídeo, nomeados adNN_descricao_HH-MM-SS.jpg na pasta frames/. Correções de ASR: no AD 01, 'ancient civilizations called The Vatican has hidden' completado com 'the third eye' (está na legenda em 0:32); no AD 01 o áudio tem um tropeço de edição em 1:35 ('donated part of the unexpected donations, to share the unexpected amounts of money'), normalizado para a frase do AD 02.",
 "falantes":falantes,"blocos":blocos}
json.dump(doc,open('VSL-Pipeline-ADS8/doc.json','w'),ensure_ascii=False,indent=1)
print(len(blocos),'ads',sum(len(b['falas']) for b in blocos),'trechos',sum(len(b['prints']) for b in blocos),'prints')
for bl in blocos:
    for f in bl['falas']:
        r=len(f['pt'])/max(1,len(f['en']))
        if r<0.85 or r>1.45: print('ratio',bl['n'],f['ts'],round(r,2),f['en'][:40])
