import json, re, os
from PIL import Image
W='VSL-Pipeline-LEANZ'
S=json.load(open(f'{W}/sentences.json')); by={s['i']:s for s in S}
fix={11:"Because in this video, you'll understand why so many celebrities, including some you see in the media every day, use this method in secret, while claiming publicly it was Ozempic or Mounjaro.",
     16:"I'm about to call the cops.",
     20:"This recipe used to be a secret exclusive to my patients in the Agenda program, but after most of them lost over 35 pounds in just 1 month without dieting, without hitting the gym, and without injecting Ozempic or Mounjaro, the recipe finally leaked.",
     25:"Dr. Jen Ashton's savory gelatin recipe was the only thing that actually helped me lose real weight.",26:None,
     29:"When I saw Dr. Jen talking about it, I thought it was just another one of those trendy methods designed to take your money.",30:None,
     39:"So, listen closely, because this weight loss recipe can be made right in your own kitchen, and if you do it exactly the… If you follow the recipe the way I'm about to show you, you'll have a slim, beautiful, and healthy body long before summer hits.",
     52:"But once I discovered and started using the salty gelatin recipe that Dr. Jen Ashton teaches, I lost 40 pounds in just 7 weeks.",53:None,
     60:"And of course, I've shared the complete recipe and step-by-step instructions for the salty gelatin that fixes your hormone levels, supercharges your metabolism, and keeps your body in constant fat-burning mode.",
     61:"Watch carefully, follow every step, and then let…"}
for i,t in fix.items():
    if t is None: del by[i]
    else: by[i]['text']=t
JEN="DRA. JEN ASHTON (avatar)"; MEL="MELISSA McCARTHY (avatar, Kelly Clarkson Show)"; KEL="KELLY OSBOURNE (avatar, live no Instagram)"; DEP1="MULHER 1 (depoimento, cabelo cacheado, 2º filho)"; DEP2="MULHER 2 (depoimento, loira, 3 semanas)"
SPK={"A":JEN,"B":MEL,"C":KEL,"D":DEP1,"E":DEP2}
minis=[((0,8),"0:00","0:38"),((9,15),"0:39","1:27"),((16,20),"1:28","2:03"),((21,24),"2:04","2:30"),((25,32),"2:31","2:54"),((33,38),"2:55","3:26"),((39,43),"3:27","4:04"),((44,46),"4:05","4:30"),((47,53),"4:31","4:59"),((54,55),"5:00","5:15"),((56,61),"5:16","6:13")]
pt=["Alguns anos atrás, eu fui convidada a participar do Today Show e decidi compartilhar uma coisa que quase ninguém conhecia até então. Eu revelei como uma mulher foi de 270 libras para 130 libras em cerca de 60 dias usando um método simples à base de gelatina. O episódio foi ao ar e, em menos de 48 horas, simplesmente sumiu. Foi tirado do ar de todos os lugares. Todas as plataformas, todos os links. Como se alguém tivesse apertado um botão para apagar da internet, como se alguém não quisesse que as pessoas vissem. E depois disso, silêncio total. Por anos, eu não ouvi ninguém falar daquele truque da gelatina de novo. Nenhuma menção, nenhuma reportagem, nada.",
 "Mas agora, em 2026, depois de 7 anos de silêncio, eu finalmente decidi vir a público de novo e explicar tudo. Mesmo sabendo que existe um risco real de tentarem derrubar este vídeo de novo. Porque, neste vídeo, você vai entender por que tantas celebridades, incluindo algumas que você vê na mídia todo dia, usam esse método em segredo, enquanto dizem publicamente que foi Ozempic ou Mounjaro. Você também vai entender por que o seu médico provavelmente nunca te falou disso, mesmo funcionando. E mesmo não tendo absolutamente nada a ver com a sua saúde. Então, assista a este vídeo até o fim. Porque eu vou te mostrar exatamente como preparar esse método da gelatina na sua própria cozinha em menos de 30 segundos, usando ingredientes simples que você provavelmente já tem em casa agora mesmo.",
 "Eu estou prestes a chamar a polícia. Eu vou soltar a bomba em cima de quem continua ensinando o truque da gelatina rosa do jeito errado no TikTok. E, se você está fazendo esse truque da gelatina do jeito que estão ensinando na internet, deixa eu te dizer agora mesmo: não vai funcionar. O que começou como uma descoberta revolucionária para emagrecer virou só mais um modismo de internet com mais de 30 milhões de visualizações no TikTok. Esta receita costumava ser um segredo exclusivo das minhas pacientes no programa Agenda, mas, depois que a maioria delas perdeu mais de 35 libras em só 1 mês sem dieta, sem academia e sem injetar Ozempic ou Mounjaro, a receita finalmente vazou.",
 "Mas aqui está o grande problema. Estão ensinando tudo errado, e muitas mulheres estão ficando frustradas. Por isso eu decidi me pronunciar num segmento exclusivo no Today Show para revelar tudo sobre a verdadeira receita da gelatina salgada que queima até 9 libras de gordura da barriga por semana. Esta receita é tão poderosa que até celebridades como Melissa McCarthy revelaram no Kelly Clarkson Show que usaram esta receita da gelatina salgada para perder pouco mais de 80 libras.",
 "A receita de gelatina salgada da Dra. Jen Ashton foi a única coisa que realmente me ajudou a perder peso de verdade. Antes, eu não conseguia nem amarrar os sapatos. Toda vez que eu sentava, a minha barriga enorme saltava pela roupa. Quando eu vi a Dra. Jen falando disso, achei que era só mais um daqueles métodos da moda feitos para pegar o seu dinheiro. Mas funciona de verdade! Eu perdi 80 libras em só 5 meses usando nada além da receita da gelatina salgada.",
 "Outra celebridade que também revelou ter usado a verdadeira receita da gelatina salgada para emagrecer é a Kelly Osbourne.",
 "Me julguem à vontade. Eu não queria encostar em Ozempic nem Mounjaro. Eu consegui perder 84 libras só comendo 1 cubo de gelatina salgada todo santo dia. Quando cheguei na minha meta, parei de comer, e estou mantendo o peso sem esforço nenhum: sem dieta, sem academia e sem jejum. Estou muito mais feliz com o meu corpo e a minha saúde agora, e é só isso que importa de verdade.",
 "Então, preste muita atenção, porque esta receita de emagrecimento pode ser feita na sua própria cozinha e, se você fizer exatamente do… Se você seguir a receita do jeito que eu vou mostrar, vai ter um corpo magro, bonito e saudável muito antes de o verão chegar. Mas, por favor, não exagere. A receita da gelatina salgada vai te fazer perder peso rápido e de forma constante sem perder nada de massa muscular. Por isso não há necessidade de consumir mais de 1 cubo desta gelatina salgada. Alguns amigos meus que também são médicos estão, na verdade, comparando o poder de emagrecimento desta gelatina salgada às canetas de Ozempic e Mounjaro.",
 "O motivo de esta receita simples ser tão poderosa é que ela conserta uma falha hormonal que vem forçando o seu corpo a estocar calorias como gordura. E, quando essa falha hormonal é consertada, o seu metabolismo acelera até 4 vezes mais, e a gordura da sua barriga, dos seus braços e das suas pernas vai sumir de vez. Os seus centímetros vão cair, as suas roupas favoritas finalmente vão servir de novo sem apertar a barriga, e a sua autoestima e confiança vão disparar.",
 "Eu tinha aquela saliência na parte de cima da barriga e tanta gordura extra que o meu estômago parecia enorme e flácido ao mesmo tempo depois que tive o meu segundo filho. Nesta foto, eu estou muito acima do peso. Eu vivia cansada. Eu tinha zero energia para qualquer coisa. A minha autoestima estava no fundo do poço, e eu sinceramente tinha vergonha do meu próprio corpo. Mas, quando descobri e comecei a usar a receita da gelatina salgada que a Dra. Jen Ashton ensina, perdi 40 libras em só 7 semanas.",
 "Hoje eu estou começando a minha jornada de emagrecimento com a receita da gelatina salgada, e em 3 semanas eu volto para mostrar os resultados. Meninas, hoje faz 3 semanas que comecei a usar a receita da gelatina salgada, e eu já perdi 31 libras.",
 "Então, se você está finalmente pronta para aprender a verdadeira receita da gelatina salgada, que pode te ajudar a perder peso e medidas sem sofrimento, preste muita atenção neste vídeo, porque eu estou expondo um grande golpe da Big Pharma feito para te deixar viciada em remédios sintéticos de emagrecimento. Eu revelei em primeira mão um veneno disfarçado de comida saudável que está bem ali nas prateleiras do seu supermercado e que está lentamente assassinando o seu metabolismo e tornando impossível você emagrecer. Então você precisa parar de colocar isso no seu carrinho toda semana. Eu também faço um resumo rápido da falha hormonal que está forçando o seu corpo a estocar cada caloria que você come como gordura na barriga. E, claro, eu compartilhei a receita completa e as instruções passo a passo da gelatina salgada que conserta os seus níveis hormonais, turbina o seu metabolismo e mantém o seu corpo em modo constante de queima de gordura. Assista com atenção, siga cada passo e depois deixe…"]
mb=[]; k=0
for (a,z),ia,iz in minis:
    falas=[]
    for i in range(a,z+1):
        if i not in by: continue
        sp=SPK[by[i]['speaker']]
        if falas and falas[-1]['falante']==sp: falas[-1]['en']+=' '+by[i]['text']
        else: falas.append({"falante":sp,"en":by[i]['text'],"pt":""})
    for f in falas: f['pt']=pt[k]; k+=1
    mb.append({"inicio":ia,"fim":iz,"prints":[],"falas":falas})
assert k==len(pt),(k,len(pt))
PICKS=[(0,"jen_ashton_today_show_abertura","Abertura: Dra. Jen Ashton (avatar, regata branca) com b-roll do Today Show e gelatina; legenda 'A few years ago, I was invited to'"),
 (3,"today_show_decided_to_share","Jen no estúdio do Today (b-roll); 'participate in the Today Show and I decided to share something'"),
 (7,"270_para_130_mulher","Mulher antes e depois com '270' riscado; 'I revealed how a woman went from'"),
 (10,"270_130_verde","'270' riscado e '130' em verde; '270 pounds to 130 pounds'"),
 (13,"gelatina_vermelha_60_days","Gelatina vermelha sendo cortada; 'in about 60 days'"),
 (15,"gelatin_based_method_lettering","Lettering 'Gelatin BASED Method'"),
 (17,"today_show_episode_aired","B-roll do Today Show; 'The episode aired'"),
 (21,"glitch_it_just_vanished","Tela com glitch colorido; 'it just vanished'"),
 (22,"no_signal_taken_down","Jen com 'NO SIGNAL' ao lado; 'It was taken down from everywhere'"),
 (24,"all_platforms_all_links","Jen com tela de ruído; 'all platforms, all links'"),
 (26,"rebel_wilson_pressed_a_button","Jen com Rebel Wilson ao lado; 'as if someone had pressed a button'"),
 (28,"mulher_biquini_erase_internet","Jen com mulher de biquíni vermelho; 'to erase it from the internet'"),
 (29,"melissa_mccarthy_want_people","Jen com Melissa McCarthy de preto; 'as if someone didn't want people to see it'"),
 (31,"kelly_osbourne_total_silence","Jen com Kelly Osbourne de cabelo roxo; 'And after that, total silence'"),
 (33,"gelatina_hortifruti_17_lbs","Gelatina roxa na forma 'HORTIFRUTI' com foto '-17 lbs'; 'For years, I didn't hear anyone talk about'"),
 (37,"gelatina_bragg_bicarbonato","Gelatina com vinagre Bragg e bicarbonato; 'No mentions, no reports, nothing'"),
 (40,"jen_pyrex_size_20_but_now_2026","Jen entre jarra Pyrex e mulher com jeans 'Size 20'; 'But now, in 2026'"),
 (44,"jen_size_4_come_forward","Jen com mulher 'Size 4'; 'I finally decided to come forward again'"),
 (47,"everything_lettering","Lettering 'EVERYTHING'; 'and explain everything'"),
 (49,"no_signal_vhs_real_risk","Tela 'NO SIGNAL' estilo VHS; 'even knowing there's a real risk'"),
 (52,"no_signal_take_this_video_down","'NO SIGNAL'; 'that they might try to take this video down again'"),
 (53,"oprah_melissa_so_many_celebrities","Jen entre Oprah e Melissa McCarthy; 'so many celebrities, including some'"),
 (58,"melissa_azul_use_in_secret","Jen com Melissa McCarthy de azul; 'use this method in secret'"),
 (61,"oprah_roxo_claiming_publicly","Jen com Oprah de roxo; 'while claiming publicly'"),
 (63,"oprah_ozempic_or_mounjaro","Oprah de roxo e Melissa; 'it was Ozempic or Mounjaro'"),
 (65,"anatomia_gordura_amarela_doctor","Jen com corpo anatômico cheio de gordura amarela; 'why your doctor has probably never mentioned this'"),
 (69,"anatomia_gordura_even_though_works","Corpo anatômico com gordura; 'even though it works'"),
 (71,"barriga_obesa_nothing_to_do","Jen entre barriga obesa e mulher obesa no mercado; 'it has absolutely nothing to do with your health'"),
 (75,"jen_pyrex_watch_this_video","Jen com jarra Pyrex e gelatina; 'So watch this video until the end'"),
 (80,"gelatina_vermelha_pyrex_under_30s","Gelatina vermelha na jarra Pyrex; 'in under 30 seconds'"),
 (86,"gelatina_pyrex_at_home_right_now","Jen com gelatina; 'that you probably already have at home right now'"),
 (88,"cubos_gelatina_call_the_cops","Cubos de gelatina vermelha e amarela; 'I'm about to call the cops'"),
 (89,"jen_preta_drop_the_bomb","Jen (blusa preta) com gelatina em forma de gelo; 'drop the bomb on anyone who keeps teaching'"),
 (91,"homem_barba_pink_gelatin_trick","Homem de barba com gelatina; 'THE PINK GELATIN TRICK'"),
 (93,"homem_wrong_way_on_tiktok","Homem; 'THE WRONG WAY ON TIKTOK'"),
 (95,"jen_gelatin_trick_lettering","Jen com cubos; lettering 'GELATIN TRICK'"),
 (97,"jen_the_way_theyre_teaching","Jen com mulher comendo gelatina; 'THE WAY THEY'RE TEACHING IT ONLINE, LET ME TELL YOU RIGHT NOW'"),
 (99,"its_not_going_to_work","Cartela 'IT'S NOT GOING TO WORK'"),
 (100,"gelatina_vermelha_verde_revolutionary","Gelatina vermelha e verde; 'REVOLUTIONARY weight loss discovery'"),
 (105,"30_million_views_on","Lettering '30 MILLION VIEWS ON'"),
 (107,"30_million_tiktok_logo","Lettering com logo do TikTok"),
 (108,"jen_fundo_azul_secret","Jen (blusa preta, bancada) em fundo azul; 'THIS RECIPE USED TO BE A SECRET'"),
 (111,"in_the_agenda_program","Lettering 'IN THE AGENDA PROGRAM'"),
 (113,"mulheres_jeans_over_35_pounds","Jen com duas mulheres mostrando jeans largos; 'OVER 35 POUNDS IN JUST 1 MONTH'"),
 (117,"watch_me_lose_50lbs","Jen com mulher 'watch me lose 50lbs'; 'without dieting, without hitting the gym'"),
 (122,"the_recipe_finally_leaked","Lettering 'the reCIPe FINALLY LeAKed' com mulher de jeans largo"),
 (124,"mulher_orando_big_problem","Mulher orando no sofá; 'But here's the big problem'"),
 (126,"mulher_geladeira_so_many_women","Mulher frustrada na geladeira; 'AND SO MANY WOMEN ARE GETTING FRUSTRATED'"),
 (133,"to_reveal_everything","Jen; lettering 'TO REVEAL EVERYTHING'"),
 (134,"the_true_salty_gelatin_recipe","Jen; lettering 'the trUe sALtY GeLAtIN reCIPe'"),
 (138,"9_pounds_of_belly_fat_per_week","Jen; lettering '9 PoUNds of BeLLY FAt Per weeK'"),
 (140,"melissa_before_after_so_powerful","Jen com Melissa McCarthy 'BEFORE / AFTER'; 'THIS RECIPE IS SO POWERFUL'"),
 (144,"melissa_prata_kelly_clarkson_show","Jen com Melissa McCarthy de prata; 'revealed on the Kelly Clarkson Show'"),
 (147,"melissa_roxo_80_pounds","Jen com Melissa McCarthy de roxo; 'to lose just over 80 pounds'"),
 (149,"gelatina_vermelha_melissa_preto","Gelatina vermelha e Melissa McCarthy de preto; 'Dr. Jen Ashton's savory gelatin recipe'"),
 (152,"melissa_kelly_clarkson_show_sofa","Melissa McCarthy (avatar) no sofá do Kelly Clarkson Show; 'was the only thing that'"),
 (156,"melissa_actually_helped_me","Melissa; 'ACTUALLY HELPED ME LOSE REAL WEIGHT'"),
 (158,"melissa_gorda_floral_tie_shoes","Melissa McCarthy mais gorda, blusa floral; 'Before, I couldn't even tie my shoes'"),
 (162,"melissa_rosa_belly_bulge","Melissa de rosa; 'my huge belly would bulge through my clothes'"),
 (166,"bragg_copo_trendy_methods","Vinagre Bragg e copo; 'just another one of those trendy methods designed to take your money'"),
 (171,"melissa_snl_80_pounds_5_months","Melissa McCarthy no palco (SNL); 'I LOST 80 POUNDS IN JUST 5 MONTHS USING NOTHING'"),
 (174,"but_the_savory_gelatin_recipe","Melissa; lettering 'BUT THE SAVORY GELATIN RECIPE'"),
 (178,"jen_fundo_preto_true_salty","Jen em fundo preto; 'the true salty gelatin recipe to lose weight is'"),
 (181,"kelly_osbourne_lettering","Lettering 'KELLY OSBOURNE'"),
 (182,"kelly_osbourne_live_judge_me","Kelly Osbourne (avatar) em live no Instagram com comentários; 'Judge me all you want'"),
 (186,"kelly_i_managed_to_lose","Kelly; lettering 'I MANAGED TO LOSE'"),
 (187,"kelly_84_pounds","Kelly; lettering '84 POUNDS'"),
 (189,"forma_cubos_gelatina_vermelha","Forma com cubos de gelatina vermelha; '1 cube of salty gelatin every single day'"),
 (197,"without_any_effort","Cartela 'WITHOUT ANY EFFORT'"),
 (202,"kelly_closeup_no_dieting","Kelly em close; 'no dieting, no gym, and no fasting'"),
 (207,"so_listen_closely","Cartela 'SO LISTEN CLOSELY'"),
 (209,"idosa_cozinha_mexendo","Idosa mexendo panela na cozinha; 'this weight loss recipe can be made right in your own kitchen'"),
 (214,"jen_fundo_azul_follow_the_recipe","Jen em fundo azul; 'If you follow the recipe the way I'm about to show you'"),
 (216,"mulheres_magras_slim_beautiful","Mulheres magras (preto, biquíni branco, vestido bege); 'slim, beautiful, and healthy body'"),
 (220,"mulheres_before_summer","Mulheres magras; 'long before summer hits'"),
 (225,"the_salty_gelatin_recipe_do_not_overdo","Jen; 'the sALtY GeLAtIN reCIPe' ('But please, do not overdo it')"),
 (230,"without_losing_any_muscle_mass","Cartela 'WITHOUT LOSING ANY MUSCLE MASS'"),
 (234,"more_than_one_cube","Jen; 'MORE THAN ONE CUBE OF THIS SALTY GELATIN'"),
 (241,"mulher_injecao_braco_gelatina","Mulher aplicando injeção no braço e gelatina; 'comparing the weight loss power of this salty gelatin'"),
 (243,"caneta_ozempic_gelatina_vermelha","Caneta de Ozempic e gelatina vermelha; 'to Ozempic and Mounjaro pens'"),
 (248,"sinapse_hormonal_glitch","Animação de sinapse; 'A HORMONAL GLITCH'"),
 (251,"celulas_azuis_store_as_fat","Animação de células azuis; 'forcing your body to store calories as fat'"),
 (256,"your_metabolism_4_times_faster","Jen; 'YOUR METABOLISM SPEEDS UP TO FOUR TIMES FASTER'"),
 (259,"celulas_gordura_amarelas","Células de gordura amarelas; 'the fat on your belly, your arms, and your legs'"),
 (262,"braco_flacido_vanish_for_good","Mulher apertando o braço flácido; 'VANISH FOR GOOD'"),
 (266,"jeans_largo_inches_drop","Mulher com jeans largo; 'Your inches will drop, your favorite clothes will finally fit again'"),
 (269,"self_esteem_confidence_skyrocket","Cartela 'AND YOUR SELF-ESTEEM AND CONFIDENCE WILL SKYROCKET'"),
 (272,"dep1_cacheada_upper_belly","Mulher 1 (cabelo cacheado) com fotos de antes no mercado; 'I used to have that upper belly bulge'"),
 (281,"dep1_in_this_photo_overweight","Foto da mulher 1 obesa; 'IN THIS PHOTO, I'M WAY OVERWEIGHT'"),
 (285,"dep1_zero_energy","Mulher 1; 'I HAD ZERO ENERGY FOR ANYTHING'"),
 (293,"dep1_using_salty_gelatin","Mulher 1; 'USING THE SALTY GELATIN RECIPE'"),
 (295,"dr_jen_ashton_teaches","Jen; lettering 'Dr. JeN AshtoN teAChes'"),
 (297,"dep1_prato_gelatina_40_pounds","Mulher 1 sorrindo com prato de gelatina; 'I lost 40 pounds in just 7 weeks'"),
 (300,"dep2_loira_starting_journey","Mulher 2 (loira) com gelatina; 'Today, I'm starting my weight loss journey'"),
 (307,"3_weeks_later","Cartela '3 WEEKS LATER'"),
 (309,"dep2_3_semanas_depois","Mulher 2 depois; 'Girls, it's been 3 weeks today'"),
 (313,"cubo_gelatina_prato_31_pounds","Cubo de gelatina vermelha no prato; 'I've already lost 31 pounds'"),
 (319,"jen_true_salty_gelatin_recipe_2","Jen; 'TRUE SALTY GELATIN RECIPE'"),
 (321,"pes_balanca","Pés na balança; 'lose weight and drop inches without the struggle'"),
 (325,"pay_close_attention_to_this_video","Jen; 'PAY CLOSE ATTENTION TO THIS VIDEO'"),
 (329,"a_major_big_pharma_scam","Jen; lettering 'A MAJOR BIG PHARMA SCAM'"),
 (337,"as_healthy_food","Jen; 'poison disguised AS HEALTHY FOOD'"),
 (338,"prateleira_supermercado","Prateleira de supermercado; 'sitting right on your grocery store shelves'"),
 (342,"slowly_mastering_your_metabolism","Jen; 'SLOWLY MASTERING YOUR METABOLISM' (ASR: murdering)"),
 (343,"impossible_to_lose_weight","Cartela 'AND MAKING IT IMPOSSIBLE FOR YOU TO LOSE WEIGHT'"),
 (350,"sinapse_hormonal_glitch_2","Animação de sinapse; 'the hormonal glitch that's forcing your body'"),
 (353,"celulas_gordura_store_every_calorie","Células de gordura amarelas; 'THAT'S FORCING YOUR BODY TO STORE EVERY CALORIE'"),
 (356,"you_eat_as_belly_fat","Células de gordura; 'YOU EAT AS BELLY FAT'"),
 (358,"complete_recipe_step_by_step","Jen; 'I'VE SHARED THE COMPLETE RECIPE AND STEP BY STEP INSTRUCTIONS'"),
 (361,"cubo_gelatina_prato_branco","Cubo de gelatina vermelha no prato branco; 'the salty gelatin that fixes your hormone levels'"),
 (364,"mao_cubo_gelatina_fat_burning","Mão pegando o cubo de gelatina; 'keeps your body in constant fat-burning mode'"),
 (369,"watch_carefully","Jen; lettering 'wAtCh CAreFULLY'"),
 (371,"watch_carefully_follow_every_step","Jen; 'wAtCh CAreFULLY FoLLow eVerY steP'"),
 (373,"jen_fim_trecho","Jen em fundo azul (fim do trecho, 6:13)")]
def tosec(t): m,s=t.split(':'); return int(m)*60+int(s)
os.makedirs('trechos/frames',exist_ok=True)
for sec,slug,leg in PICKS:
    assert re.fullmatch(r'[a-z0-9_]+',slug),slug
    tgt=next((m for m in mb if tosec(m['inicio'])<=sec<=tosec(m['fim'])),None)
    if tgt is None: tgt=[m for m in mb if tosec(m['fim'])<sec][-1]; sec_ts=tosec(tgt['fim'])
    else: sec_ts=sec
    fn=f"t02_{slug}_00-{sec_ts//60:02d}-{sec_ts%60:02d}.jpg"
    Image.open(f'{W}/full/{sec:05d}.jpg').save(f'trechos/frames/{fn}',quality=88)
    tgt['prints'].append({"ts":f"{sec_ts//60}:{sec_ts%60:02d}","legenda":leg,"arquivo":fn})
bloco={"n":2,"titulo":"TRECHO 02 — 'Leanzene - VSL' (Drive), LEAD 0:00 → 6:13 — Dra. Jen Ashton (avatar): o episódio do Today Show apagado e a verdadeira receita da gelatina salgada","inicio":"0:00","fim":"6:13","mini":mb,
 "fonte_trecho":"Vídeo 'Leanzene - VSL.mp4' (Drive, 54:13 no total, 1280x720 horizontal), trecho 0:00 → 6:13. Dois cenários da Dra. Jen Ashton (avatar): regata branca com b-roll lateral (0:00 → 1:27) e blusa preta em fundo azul (1:28 em diante). Avatares de Melissa McCarthy (Kelly Clarkson Show) e Kelly Osbourne (live no Instagram), mais 2 depoimentos. Correções de ASR: 'I'm about to call the cops' mantido como falado (legenda 'I'M ABOUT TO CALL THE COPS ON'); 'Dr.' + 'Jen Ashton' unidos; cortes de edição em 0:53 ('including some… you see in the media') e 3:27 ('if you do it exactly the… If you follow'); 'slowly murdering your metabolism' (áudio) x legenda 'SLOWLY MASTERING YOUR METABOLISM': mantido o áudio; o trecho termina no meio da frase ('and then let…').",}
json.dump(bloco,open('trechos/t02_leanzene_lead.json','w'),ensure_ascii=False,indent=1)
print('minis',len(mb),'falas',sum(len(m['falas']) for m in mb),'prints',sum(len(m['prints']) for m in mb))
