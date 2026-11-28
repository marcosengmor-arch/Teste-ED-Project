import json, re, os
from PIL import Image
W='VSL-Pipeline-T04'
S=json.load(open(f'{W}/sentences.json')); by={s['i']:s for s in S}
fix={1:"Pay close attention for the next 32 seconds because Dr. Rhonda Patrick is about to reveal the recipe.",2:None,
     7:"I learned this recipe during a private $3,000 consultation with Dr. Rhonda Patrick back when she worked as an endocrinologist in Hollywood.",8:None,
     14:"Kelly Clarkson, Rebel Wilson, Adele, Serena Williams: they all use this trick.",
     17:"Thank you, Dr. Rhonda Patrick.",18:None,
     20:"After seeing countless videos online teaching the wrong version of this recipe, I decided to record a video showing the truth.",
     25:"She lost almost 24 pounds in just 21 days because this recipe activates the same GLP-1 fat-burning switch used by weight loss injections, without needles, without extreme diets, and without spending thousands of dollars.",
     31:"So if this video appeared for you right now, stay with me, because when you realize just how simple this really…"}
for i,t in fix.items():
    if t is None: del by[i]
    else: by[i]['text']=t
OPR="OPRAH WINFREY (avatar, podcast)"; RHO="DRA. RHONDA PATRICK (avatar, regata verde, bancada com matcha)"; MEL="MELISSA McCARTHY (avatar, óculos escuros, selfie)"
SPK={"A":OPR,"B":RHO,"C":MEL}
minis=[((0,2),"0:00","0:13"),((3,6),"0:14","0:35"),((7,12),"0:36","1:06"),((13,19),"1:07","1:30"),((20,25),"1:31","2:02"),((26,31),"2:03","2:31")]
pt=["O polêmico truque do matcha que a Melissa McCarthy usou para ir do tamanho XL ao tamanho S está viralizando nas redes sociais. Preste muita atenção pelos próximos 32 segundos, porque a Dra. Rhonda Patrick está prestes a revelar a receita.",
 "A verdadeira receita de matcha que a Melissa McCarthy usou para perder 60 libras não é a que está sendo compartilhada por todas as redes sociais. Aquela versão simplesmente não funciona. Hoje eu vou te mostrar a versão correta, uma versão até 3 vezes mais poderosa que o Mounjaro. Então vá ao Walmart e pegue um pacote simples de matcha, porque a Melissa McCarthy está prestes a te mostrar exatamente como você pode preparar esta receita em casa a partir de hoje.",
 "Eu aprendi esta receita numa consulta particular de $3.000 com a Dra. Rhonda Patrick, na época em que ela trabalhava como endocrinologista em Hollywood. É a mesma receita que as minhas amigas Kelly Clarkson e Rebel Wilson usam para derreter gordura rápido. Sinceramente, é quase impossível começar esta receita hoje e não perder pelo menos 15 libras. Foi a melhor coisa que eu já fiz, porque eu não me sentia mais confortável na frente das câmeras. Eu me escondia atrás de roupas largas e escuras, mas, em só 10 dias, a minha barriga murchou como um balão.",
 "E não foi só eu. Kelly Clarkson, Rebel Wilson, Adele, Serena Williams: todas usam este truque. A verdade é que nenhuma celebridade quer continuar usando Ozempic para sempre, lidar com efeitos colaterais ou parar de comer as comidas que ama. Eu adaptei todo o meu estilo de vida com este truque simples do matcha. Obrigada, Dra. Rhonda Patrick. Eu senti que tinha a responsabilidade de compartilhar isso com outras mulheres.",
 "Depois de ver inúmeros vídeos na internet ensinando a versão errada desta receita, eu decidi gravar um vídeo mostrando a verdade. O resultado? Mais de 2 milhões de visualizações e pessoas completamente chocadas ao descobrir que algo tão simples, custando menos de um dólar, pudesse ser tão poderoso. Quase ninguém entende por que isto funciona. A minha prima foi a primeira pessoa em quem eu testei isto, e não, não foi sorte. Ela perdeu quase 24 libras em só 21 dias, porque esta receita ativa o mesmo interruptor de queima de gordura do GLP-1 usado pelas injeções de emagrecimento, sem agulhas, sem dietas extremas e sem gastar milhares de dólares.",
 "E, antes de você revirar os olhos e dizer que isso é impossível, eu testei este mecanismo ao vivo para provar. Quando esta receita é preparada do jeito certo, e não do jeito que viralizou, você ainda consegue perder até 26 libras até o fim de outubro e finalmente fazer de 2026 o ano em que o seu corpo muda de verdade. Eu não estou criando suspense. Não estou vendendo atalho. Eu vou te dar a receita exata para você fazer isso hoje. Então, se este vídeo apareceu para você agora, fique comigo, porque, quando você perceber como isto é simples de verdade…"]
mb=[]; k=0
for (a,z),ia,iz in minis:
    falas=[]
    for i in sorted(by):
        if not (a<=i<=z): continue
        sp=SPK[by[i]['speaker']]
        if falas and falas[-1]['falante']==sp: falas[-1]['en']+=' '+by[i]['text']
        else: falas.append({"falante":sp,"en":by[i]['text'],"pt":""})
    for f in falas: f['pt']=pt[k]; k+=1
    mb.append({"inicio":ia,"fim":iz,"prints":[],"falas":falas})
assert k==len(pt),(k,len(pt))
PICKS=[(0,"oprah_podcast_controversial","Abertura: Oprah (avatar) no sofá com microfone de podcast; legenda 'controversial matcha trick'"),
 (2,"melissa_mccarthy_tapete_vermelho","Melissa McCarthy antes e depois no tapete vermelho; 'McCarthy... go from a size XL to a size S'"),
 (6,"matcha_tigela_viral","Mão batendo matcha na tigela; 'viral on social'"),
 (8,"oprah_pay_close_32_seconds","Oprah; 'Pay close attention for the next 32 seconds'"),
 (11,"rhonda_patrick_laboratorio","Foto de Rhonda Patrick (jaleco, pipeta) em moldura; 'Rhonda Patrick is about'"),
 (14,"rhonda_regata_verde_copo_matcha","Dra. Rhonda Patrick (avatar, regata verde) na bancada com copo de matcha, caixa 'ORGANIC MATCHA', vinagre e limões; 'The real matcha'"),
 (16,"melissa_antes_depois_roxo","Melissa McCarthy antes e depois (vestido roxo e dourado) em moldura; 'recipe that Melissa McCarthy used to lose 60 pounds'"),
 (19,"matcha_batendo_tiktok","Matcha sendo batido com logo do TikTok; 'is not the one being shared all over social media'"),
 (22,"copo_gelo_x_vermelho","Copo com gelo e X vermelho; 'That version simply doesn't work'"),
 (23,"rhonda_today_im_going_to_show","Dra. Rhonda; 'Today, I'm going to show you the correct version'"),
 (25,"grafico_mounjaro_efficiency","Gráfico 'Mounjaro Efficiency in Relation to Duration of Use' x 'Efficiency of the Matcha Method'; 'a version 3 times more powerful than Mounjaro'"),
 (29,"prateleira_matcha_walmart_8_99","Prateleira com potes de 'Premium Matcha Green Tea' e etiqueta $8.99; 'So go to Walmart and grab a simple package of matcha'"),
 (32,"rhonda_melissa_is_about_to_show","Dra. Rhonda gesticulando; 'because Melissa McCarthy is about to show you exactly'"),
 (34,"copo_matcha_mexendo_prepare","Copo de matcha sendo mexido; 'how you can prepare this recipe at home starting today'"),
 (37,"melissa_selfie_oculos_i_learned","Melissa McCarthy (avatar, óculos escuros, moletom) em selfie ao ar livre; 'I learned this recipe during a private'"),
 (39,"melissa_3000_consultation","Melissa; '$3,000 consultation with Dr. Rhonda Patrick'"),
 (42,"rhonda_e_melissa_foto","Foto de Rhonda Patrick e Melissa McCarthy juntas em moldura; 'back when she worked as an endocrinologist in Hollywood'"),
 (46,"kelly_clarkson_matcha_cozinha","Kelly Clarkson (avatar) preparando matcha na cozinha; 'my friends Kelly Clarkson and Rebel Wilson'"),
 (48,"rebel_wilson_bebendo_matcha","Rebel Wilson (avatar) bebendo matcha de canudo; 'use to melt fat quickly'"),
 (51,"melissa_impossible_to_start","Melissa; 'it's almost impossible to start this recipe today'"),
 (53,"antes_depois_mulheres_15_pounds","Antes e depois de mulheres em moldura; 'and not lose at least 15 pounds'"),
 (56,"melissa_the_best_thing_i_ever_did","Melissa; 'It was the best thing I ever did'"),
 (61,"melissa_gorda_tapete_hide_behind","Melissa McCarthy mais gorda no tapete vermelho; 'I used to hide behind loose, dark clothes'"),
 (63,"melissa_jeans_dark_clothes","Melissa de jaqueta jeans; 'dark clothes'"),
 (64,"melissa_espelho_regata_preta_10_days","Melissa magra no espelho (regata preta); 'but in just 10 days, my belly deflated like a balloon'"),
 (67,"melissa_espelho_just_me","Melissa no espelho; 'And it wasn't just me'"),
 (68,"kelly_clarkson_copo_matcha_moldura","Kelly Clarkson com copo de matcha em moldura; 'Kelly Clarkson'"),
 (69,"rebel_wilson_copo_matcha_moldura","Rebel Wilson com copo de matcha; 'Rebel Wilson'"),
 (70,"adele_copo_matcha_moldura","Adele com copo de matcha; 'Adele'"),
 (71,"serena_williams_copo_matcha","Serena Williams com copo de matcha; 'Serena Williams'"),
 (72,"melissa_they_all_use_this_trick","Melissa; 'They all use this trick'"),
 (75,"canetas_ozempic_no_celebrity","Canetas de Ozempic; 'no celebrity wants to keep using Ozempic forever'"),
 (78,"caneta_ozempic_mao_side_effects","Caneta de Ozempic na mão; 'deal with side effects'"),
 (79,"mulher_carro_hamburguer_the_foods","Mulher comendo hambúrguer no carro; 'or stop eating the foods they love'"),
 (80,"melissa_cozinha_matcha_i_adapted","Melissa McCarthy (avatar) na cozinha batendo matcha com saco 'ORGANIC MATCHA'; 'I adapted my entire lifestyle'"),
 (84,"melissa_cozinha_sorrindo_matcha_trick","Melissa na cozinha sorrindo; 'with this simple matcha trick'"),
 (85,"melissa_thank_you_dr_patrick","Melissa (selfie); 'Thank you, Dr. Rhonda Patrick'"),
 (88,"melissa_responsibility_women","Melissa; 'I felt that I had a responsibility to share this with other women'"),
 (91,"rhonda_after_seeing_countless_videos","Dra. Rhonda; 'After seeing countless videos online'"),
 (92,"mulher_pb_bebendo_videos_online","Mulher bebendo em P&B; 'videos online teaching the wrong version'"),
 (93,"liquidificador_pb_wrong_version","Liquidificador em P&B; 'wrong version of this recipe'"),
 (95,"rhonda_decided_to_record","Dra. Rhonda; 'I decided to record a video showing the truth'"),
 (97,"rhonda_cozinha_desfocada_more_than_2","Rhonda na cozinha (desfocado); 'More than 2 million views'"),
 (98,"youtube_matcha_video_million_views","Página do YouTube com o vídeo 'Matcha Green Tea' em moldura; '2 million views'"),
 (100,"antes_depois_floral_verde","Antes e depois (blusa floral e verde) em moldura; 'people completely shocked to discover'"),
 (102,"antes_depois_cinza_costing","Antes e depois (cinza e preto); 'that something so simple, costing'"),
 (103,"antes_depois_azul_a_dollar","Antes e depois (azul); 'less than a dollar'"),
 (104,"antes_depois_rosa_so_powerful","Antes e depois (vestido rosa) em moldura rosa; 'could be so powerful'"),
 (105,"rhonda_almost_no_one_understands","Dra. Rhonda; 'Almost no one understands why this works'"),
 (107,"rhonda_e_prima_brindando_matcha","Rhonda e a prima brindando com copos de matcha; 'My cousin was the first person I tested this on'"),
 (110,"prima_antes_depois_espelho","Prima antes e depois no espelho (regata vermelha e verde); 'She lost almost 24 pounds in just 21 days'"),
 (113,"glp1_start_action_animacao","Animação 'GLP-1 → START ACTION' do receptor; 'because this recipe activates the same GLP-1 fat-burning switch'"),
 (116,"moleculas_azuis_fat_burning","Animação de moléculas azuis; 'fat-burning switch used by weight loss injections'"),
 (119,"mulher_barriga_needles","Mulher apertando a barriga; 'without needles'"),
 (120,"mulher_salada_extreme_diets","Mulher comendo salada; 'without extreme diets'"),
 (121,"notas_dolar_without_spending","Notas de dólar; 'and without spending thousands of dollars'"),
 (124,"rhonda_live_instagram_roll_your_eyes","Rhonda em 'live' no Instagram em moldura; 'before you roll your eyes and say this is impossible'"),
 (126,"rhonda_live_i_tested_this_mechanism","Rhonda em live despejando no copo; 'I tested this mechanism live to prove it'"),
 (129,"saco_matcha_made_in_japan","Saco de matcha 'MADE IN JAPAN' na toalha xadrez; 'When this recipe is prepared the right way'"),
 (131,"xicara_matcha_agua_and_not","Xícara com matcha e água; 'and not the way that went viral'"),
 (133,"antes_depois_loira_you_can_still","Antes e depois (mulher loira) em moldura; 'you can still lose'"),
 (134,"antes_depois_26_pounds","Antes e depois (top marrom) em moldura; '26 pounds by the end of October'"),
 (137,"antes_depois_make_2026","Antes e depois (cinza e preto); 'and finally make 2026'"),
 (138,"antes_depois_preto_your_body","Antes e depois (top preto); 'the year your body truly changes'"),
 (140,"rhonda_im_not_building_suspense","Dra. Rhonda; 'I'm not building suspense. I'm not selling a shortcut.'"),
 (143,"matcha_verde_close_the_exact","Close do matcha verde; 'I'm gonna give you the exact recipe'"),
 (144,"jarra_matcha_you_can_do_this","Jarra com matcha; 'so you can do this today'"),
 (145,"rhonda_if_this_video_appeared","Dra. Rhonda; 'So if this video appeared for you right now'"),
 (147,"rhonda_stay_with_me","Dra. Rhonda; 'stay with me, because when you realize'"),
 (150,"rhonda_just_how_simple","Dra. Rhonda; 'just how simple this really…' (fim do trecho, 2:31)")]
def tosec(t): m,s=t.split(':'); return int(m)*60+int(s)
os.makedirs('trechos/frames',exist_ok=True)
for sec,slug,leg in PICKS:
    assert re.fullmatch(r'[a-z0-9_]+',slug),slug
    tgt=next((m for m in mb if tosec(m['inicio'])<=sec<=tosec(m['fim'])),None)
    if tgt is None: tgt=[m for m in mb if tosec(m['fim'])<sec][-1]; sec_ts=tosec(tgt['fim'])
    else: sec_ts=sec
    fn=f"t04_{slug}_00-{sec_ts//60:02d}-{sec_ts%60:02d}.jpg"
    Image.open(f'{W}/full/{sec:05d}.jpg').save(f'trechos/frames/{fn}',quality=88)
    tgt['prints'].append({"ts":f"{sec_ts//60}:{sec_ts%60:02d}","legenda":leg,"arquivo":fn})
bloco={"n":4,"titulo":"TRECHO 04 — 'LeafTide 23/09' (Drive), LEAD 0:00 → 2:31 — O truque do matcha da Melissa McCarthy e a Dra. Rhonda Patrick (avatares)","inicio":"0:00","fim":"2:31","mini":mb,
 "fonte_trecho":"Vídeo 'LeafTide 23/09' (Drive, 1:03:03 no total, 576x720 vertical), trecho 0:00 → 2:31. Avatares: Oprah (podcast, abertura), Dra. Rhonda Patrick (regata verde, bancada com matcha, vinagre de maçã, sal rosa e limões), Melissa McCarthy (selfie de óculos escuros e cozinha), Kelly Clarkson, Rebel Wilson, Adele e Serena Williams com copos de matcha. Mesma estrutura do trecho 03 (SodaSlim) com o produto trocado: matcha no lugar do bicarbonato. Correções de ASR: 'Dr.' + 'Rhonda Patrick' unidos; 'online, online' deduplicado; o trecho termina no meio da frase ('just how simple this really…')."}
json.dump(bloco,open('trechos/t04_leaftide_lead.json','w'),ensure_ascii=False,indent=1)
print('minis',len(mb),'falas',sum(len(m['falas']) for m in mb),'prints',sum(len(m['prints']) for m in mb))
