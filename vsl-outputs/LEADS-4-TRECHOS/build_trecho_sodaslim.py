import json, re, os
from PIL import Image
W='VSL-Pipeline-SODASLIM'
S=json.load(open(f'{W}/sentences.json')); by={s['i']:s for s in S}
fix={8:"I learned this shot in a $3,000 private consultation with Dr. Ania.",9:None,
     14:"But in just 10 days of taking this shot every morning, the fat started melting like a balloon deflating.",
     18:"Thank you, Dr. Ania.",19:None,
     24:"After seeing countless videos online teaching the wrong version of this shot, I decided to record a video showing the truth.",
     40:"Now let's test Dr. Ania's baking soda water shot.",41:None,
     49:"After all the buzz, this baking soda trick left the celebrity world and made its way to you.",
     51:"And to prove once again that this method works for anyone, I brought renowned physician Dr. Jennifer Ashton to talk about this baking soda water shot and how it can help you lose weight in record time, with no side effects.",52:None,
     53:"Hi, I'm Dr. Jennifer Ashton, and I'm a renowned physician.",54:None,
     60:"Thank God I started taking Dr. Ania's baking soda water shot.",61:None,
     62:"Honestly, I still can't… I can't believe it.",
     67:"Dr. Ania, people deserve to know about this method.",68:None,
     70:"What you're about to see is a slap in the face to diets, workout programs, and those influencers who say you need to eat like a rabbit to lose weight.",
     72:"The only reason this isn't on the cover of every newspaper and magazine is because the pharmaceutical industry has been manipulating this market for years."}
for i,t in fix.items():
    if t is None: del by[i]
    else: by[i]['text']=t
by[23.5]={"i":23.5,"speaker":"D","start_ms":92000,"end_ms":95500,"text":"With this simple baking soda trick, I didn't have to change anything about my…"}
by[24]['start_ms']=96000
ANIA="DRA. ANIA (avatar, blazer azul claro, 'obesity specialist from Yale')"; OPR="OPRAH WINFREY (avatar)"; M1="MULHER 1 (UGC, com bebê)"; M2="MULHER 2 (depoimento, regata preta)"; M3="MULHER 3 (demonstração com os copos)"; JEN="DRA. JENNIFER ASHTON (avatar)"; MAE="MÃE (depoimento, loira, pós-menopausa)"
SPK={"A":M1,"B":ANIA,"C":OPR,"D":M2,"E":M3,"F":MAE}
over={53:JEN}
minis=[((0,1),"0:00","0:04"),((2,7),"0:05","0:34"),((8,20),"0:35","1:21"),((21,23.5),"1:22","1:35"),((24,35),"1:36","2:35"),((36,45),"2:36","2:55"),((46,52),"2:56","3:38"),((53,69),"3:39","4:28"),((70,76),"4:29","5:05"),((77,82),"5:06","5:32")]
pt=["Este é o verdadeiro shot de água com bicarbonato da Oprah. Eu testei e perdi mais de 11 libras em só 10 dias.",
 "O verdadeiro shot de água com bicarbonato que a Oprah usou para perder mais de 51 libras contém um ingrediente que nenhuma outra versão circulando na internet tem. É por isso que ele funciona e as outras não. Hoje você vai descobrir a versão correta, uma versão até 6 vezes mais poderosa que o Mounjaro. E sim, eu vou mesmo te mostrar a fórmula completa. Como especialista em obesidade de Yale, eu juro pela minha carreira que você vai perder pelo menos 9 libras até a próxima segunda-feira com este shot. Então pegue papel e caneta, porque você vai querer anotar isto.",
 "Eu aprendi este shot numa consulta particular de $3.000 com a Dra. Ania. É o mesmo shot que as minhas amigas Kelly Clarkson e Adele usam para derreter gordura rápido. Sinceramente, é quase impossível começar este ritual hoje e não perder pelo menos 9 libras em 10 dias. Foi a melhor coisa que eu já fiz, porque eu não me sentia confortável na frente das câmeras. Depois que parei o Ozempic e ganhei 20 libras de volta, achei que nunca mais conseguiria emagrecer sem depender de injeções para sempre. Mas, em só 10 dias tomando este shot toda manhã, a gordura começou a derreter como um balão murchando. E não foi só eu. A verdade é que nenhuma celebridade quer ficar no Ozempic ou no Mounjaro para sempre, lidar com efeitos colaterais ou abrir mão das comidas que ama. Com este shot simples de bicarbonato, eu não precisei mudar nada no meu estilo de vida. Obrigada, Dra. Ania. Eu senti a responsabilidade de compartilhar isso com outras mulheres.",
 "Eu me escondia atrás de roupas largas e escuras, mas, em só 10 dias, a gordura teimosa da barriga simplesmente desapareceu. E não foi só eu. As minhas 2 irmãs testaram este shot também. Com este truque simples do bicarbonato, eu não precisei mudar nada no meu…",
 "Depois de ver inúmeros vídeos na internet ensinando a versão errada deste shot, eu decidi gravar um vídeo mostrando a verdade. O resultado? Mais de 18 milhões de visualizações e pessoas completamente chocadas que algo tão simples, custando menos de $2, pudesse ser tão poderoso. E, ao contrário do que todo mundo pensa, o bicarbonato vai muito além de um simples ingrediente de cozinha. Quando combinado com limão, água gelada e este pó bariátrico amarelo, ele funciona ativando a liberação imediata de 2 hormônios da saciedade que estavam adormecidos no seu corpo. Os mesmos que são replicados de forma sintética e perigosa por remédios como Ozempic e Mounjaro. Mas aqui está o que ninguém está falando. A versão que circula na internet ativa esses hormônios por só algumas horas. A versão correta mantém esses hormônios ativos 24 horas por dia, mesmo enquanto você dorme. É por isso que o peso vai embora e não volta. O seu apetite desaparece. O seu corpo começa a queimar a gordura estocada na barriga, nos braços e nas coxas 24 horas por dia, 7 dias por semana.",
 "Aqui temos 2 fontes de gordura e carboidratos, parecidas com o que temos no nosso corpo. Vamos adicionar só água pura. Viu, a gordura continua lá. A mesma coisa acontece no seu corpo. Agora vamos testar o shot de água com bicarbonato da Dra. Ania. Vamos despejar sobre a gordura e ver o que acontece. Viu, a gordura está derretendo. Funciona de verdade. Imagine isso queimando toda a gordura indesejada do seu corpo.",
 "É como enganar o seu metabolismo para que ele faça exatamente o que você quer. Simples, natural, e funciona já no primeiro dia. Com só 1 colher por dia, você vai precisar trocar o guarda-roupa inteiro em uma semana. Depois de todo o alvoroço, este truque do bicarbonato saiu do mundo das celebridades e chegou até você. Ele já ajudou mais de 121.300 homens e mulheres entre 25 e 80 anos, dos Estados Unidos ao Canadá, ativando a queima automática de mais de 11 libras de gordura a cada 10 dias, sem mudar um único segundo da rotina. E, para provar mais uma vez que este método funciona para qualquer pessoa, eu trouxe a renomada médica Dra. Jennifer Ashton para falar sobre este shot de água com bicarbonato e como ele pode te ajudar a emagrecer em tempo recorde, sem efeitos colaterais.",
 "Oi, eu sou a Dra. Jennifer Ashton, e sou uma médica renomada.",
 "Depois da menopausa, o meu corpo nunca mais foi o mesmo. Eu me sentia inchada, pesada, sem atrativo, e sabia que precisava mudar alguma coisa. Mas, com a minha rotina maluca de mãe, eu simplesmente não conseguia seguir uma dieta nem fazer os exercícios que o meu médico recomendava. Eu tentei Ozempic por 3 meses. Perdi peso, mas parei por causa da náusea, e o peso voltou em dobro em menos de um mês. Graças a Deus eu comecei a tomar o shot de água com bicarbonato da Dra. Ania. Sinceramente, eu ainda não… eu não consigo acreditar. Funciona de verdade! Eu perdi 38 libras sem mudar absolutamente nada na minha dieta. Continuo comendo a minha pizza às sextas e o meu chocolate quente de manhã. Estou gravando este vídeo porque você precisa compartilhar isso com todo mundo. Dra. Ania, as pessoas merecem conhecer este método. Se funcionou para mim, alguém que vive na correria, pode funcionar para qualquer pessoa.",
 "O que você está prestes a ver é um tapa na cara das dietas, dos programas de treino e daqueles influenciadores que dizem que você precisa comer como um coelho para emagrecer. Você está prestes a descobrir algo comprovado cientificamente pelos maiores pesquisadores de Yale e Harvard. O único motivo de isto não estar na capa de todo jornal e revista é que a indústria farmacêutica vem manipulando este mercado há anos. Eles querem manter pessoas como você dependentes e presas em tratamentos longos e caros. Quando você seguir este passo a passo, vai ativar de forma segura e permanente os hormônios que vão forçar a gordura para fora, não importa o quanto você coma. Sem remédios caros nem cirurgias. Isto funciona independentemente da sua idade, genética ou histórico de peso.",
 "Então, aqui está o convite que eu tenho para você. Você está disposta a ver como um simples shot de bicarbonato misturado com limão e este pó amarelo de $2 vai te fazer perder pelo menos 9 libras na semana que vem, mesmo comendo mais e se exercitando menos? Se você disse sim, ótimo! Eu já consigo ver que você é uma mulher inteligente. Agora eu vou te mostrar o clipe da minha entrevista com a Oprah, onde eu explico exatamente como preparar este shot do jeito certo. Preste muita atenção em cada detalhe."]
mb=[]; k=0
for (a,z),ia,iz in minis:
    falas=[]
    for i in sorted(by):
        if not (a<=i<=z): continue
        sp=over.get(i) or SPK[by[i]['speaker']]
        if falas and falas[-1]['falante']==sp: falas[-1]['en']+=' '+by[i]['text']
        else: falas.append({"falante":sp,"en":by[i]['text'],"pt":""})
    for f in falas: f['pt']=pt[k]; k+=1
    mb.append({"inicio":ia,"fim":iz,"prints":[],"falas":falas})
assert k==len(pt),(k,len(pt))
PICKS=[(0,"mulher_bebe_this_is_the_real","Abertura: mulher (UGC) com bebê no colo; legenda 'THIS IS THE REAL'"),
 (1,"baking_soda_water_shot_from_oprah","Lettering 'BAKING SODA' sobre mulher com caixa; 'WATER SHOT FROM OPRAH'"),
 (4,"11_pounds","Mulher com bebê; lettering '11 POUNDS'"),
 (5,"10_days","Mulher com bebê; lettering '10 DAYS'"),
 (6,"ania_bandeja_bicarbonato_limao","Dra. Ania (avatar, blazer azul claro, óculos) com bandeja de bicarbonato Arm & Hammer, limão e copo; 'THE REAL BAKING SODA WATER SHOT'"),
 (8,"oprah_oculos_51_pounds","Oprah de óculos escuros; 'THAT OPRAH USED TO LOSE OVER 51 POUNDS'"),
 (9,"oprah_azul_magra","Oprah magra de azul; 'Oprah'"),
 (10,"contains_one_ingredient","Cartela 'CONTAINS ONE INGREDIENT'"),
 (13,"no_other_version_circulating","Cartela 'THAT NO OTHER VERSION CIRCULATING ON THE INTERNET HAS'"),
 (18,"correct_version_lettering","Dra. Ania; lettering 'CORRECT VERSION'"),
 (19,"caixas_mounjaro_a_version","Caixas de Mounjaro; 'A VERSION'"),
 (20,"6x_more_powerful","Caixas de Mounjaro; lettering '6X MORE POWERFULL'"),
 (21,"mounjaro_caneta_lettering","Caneta de Mounjaro; lettering 'MOUNJARO'"),
 (23,"mulher_carro_copo_full_formula","Mulher loira no carro com copo e caixa de bicarbonato; 'AND YES I'M ACTUALLY GONNA SHOW YOU THE FULL FORMULA'"),
 (25,"mulher_top_amarelo_yale","Mulher magra de top amarelo; 'AS AN OBESITY SPECIALIST FROM YALE'"),
 (27,"ania_i_swear_on_my_career","Dra. Ania; 'I SWEAR ON MY CAREER'"),
 (30,"next_monday","Cartela 'NEXT MONDAY'; 'WITH THIS SHOT'"),
 (32,"ania_grab_a_pen_and_paper","Dra. Ania; 'SO GRAB A PEN AND PAPER'"),
 (35,"oprah_avatar_jardim","Oprah (avatar) no jardim; 'I LEARNED THIS SHOT IN A'"),
 (37,"oprah_3000_dollars","Oprah; lettering '$3,000'"),
 (38,"ania_e_oprah_private_consultation","Dra. Ania e Oprah abraçadas; 'PRIVATE CONSULTATION WITH DOCTOR ANIA'"),
 (41,"kelly_clarkson_branco","Kelly Clarkson de branco; 'Kelly Clarkson'"),
 (43,"adele_preto","Adele de preto; 'Adele... USE TO MELT FAT FAST'"),
 (46,"mulher_espelho_preta_impossible","Mulher gorda de preto no espelho; 'IT'S ALMOST IMPOSSIBLE TO START THIS RITUAL TODAY'"),
 (49,"mulher_espelho_9_pounds","Mulher no espelho; lettering '9 POUNDS'"),
 (51,"oprah_best_thing_i_ever_did","Oprah; 'IT WAS THE BEST THING I EVER DID'"),
 (52,"oprah_pb_didnt_feel_comfortable","Oprah em P&B; 'BECAUSE I DIDN'T FEEL COMFORTABLE IN FRONT OF CAMERAS'"),
 (56,"oprah_20_pounds","Oprah; lettering '20 POUNDS' ('AFTER I STOPPED OZEMPIC AND GAINED')"),
 (57,"oprah_back_glitch","Oprah; lettering 'BACK' em vermelho com glitch"),
 (60,"oprah_without_depending_injections","Oprah; 'WITHOUT DEPENDING ON INJECTIONS FOREVER'"),
 (62,"oprah_bege_bebendo_copo","Oprah de bege bebendo o shot no gramado; 'BUT IN JUST 10 DAYS OF TAKING THIS SHOT EVERY MORNING'"),
 (64,"fat_started_melting","Cartela 'FAT STARTED MELTING'"),
 (66,"like_a_balloon_deflating","Cartela 'LIKE A BALLOON DEFLATING'"),
 (68,"oprah_no_celebrity_ozempic","Oprah; 'THE TRUTH IS NO CELEBRITY WANTS TO STAY ON OZEMPIC OR SEMAGLUTIDE FOREVER'"),
 (71,"oprah_deal_with_side_effects","Oprah; 'DEAL WITH SIDE EFFECTS OR GIVE UP THE FOODS THEY LOVE'"),
 (74,"oprah_cozinha_bicarbonato_copo","Oprah na cozinha com caixa de bicarbonato e copo; 'WITH THIS SIMPLE BAKING SODA SHOT'"),
 (76,"mulher_moletom_cozinha_lifestyle","Mulher loira de moletom na cozinha; 'I DIDN'T HAVE TO CHANGE ANYTHING ABOUT MY LIFESTYLE'"),
 (79,"oprah_thank_you_doctor_ania","Oprah; 'THANK YOU DOCTOR ANIA'"),
 (80,"oprah_responsibility_other_women","Oprah; 'I FELT A RESPONSIBILITY TO SHARE THIS WITH OTHER WOMEN'"),
 (82,"mulher2_regata_preta_baggy","Mulher 2 (regata preta) segurando calça larga; 'I USED TO HIDE BEHIND BAGGY DARK CLOTHES'"),
 (85,"mulher2_10_days","Mulher 2; lettering '10 DAYS'"),
 (86,"mulher2_stubborn_belly_fat","Mulher 2; 'THE STUBBORN BELLY FAT SIMPLY DISAPPEARED'"),
 (90,"irmas_antes_depois","Fotos de antes e depois das irmãs; 'MY TWO SISTERS TRIED THIS SHOT TOO'"),
 (92,"baking_soda_lettering_cozinha","Lettering 'BAKING SODA' sobre mulher na cozinha"),
 (94,"mulher2_didnt_have_to_change","Mulher 2; 'I DIDN'T HAVE TO CHANGE ANYTHING ABOUT MY LIFESTYLE'"),
 (96,"ania_countless_videos_online","Dra. Ania; 'AFTER SEEING COUNTLESS VIDEOS ONLINE'"),
 (98,"copo_pb_wrong_version","Copo e bicarbonato em P&B; 'TEACHING THE WRONG VERSION OF THIS SHOT'"),
 (100,"caixa_bicarbonato_pb_record_video","Caixa de bicarbonato em P&B; 'I DECIDED TO RECORD A VIDEO SHOWING THE TRUTH'"),
 (104,"ania_18_million_views","Dra. Ania; lettering '18 MILLION VIEWS'"),
 (106,"mulher_before_shocked","Mulher gorda 'before'; 'AND PEOPLE COMPLETELY SHOCKED'"),
 (107,"mulher_cardigan_something_so_simple","Mulher de cardigã lilás; 'THAT SOMETHING SO SIMPLE'"),
 (109,"less_than_2_dollars","Mulher com jeans largo; lettering 'LESS THAN $2'"),
 (110,"less_than_2_so_powerful","Lettering 'LESS THAN $2 SO POWERFUL'"),
 (114,"ania_baking_soda_goes_way_beyond","Dra. Ania; 'BAKING SODA GOES WAY BEYOND A SIMPLE KITCHEN INGREDIENT'"),
 (117,"bancada_limao_copo_gelo","Mãos na bancada com limão, copo com gelo e bicarbonato; 'WHEN COMBINED WITH LEMON'"),
 (119,"yellow_bariatric_powder","Bancada; 'ICE COLD WATER AND THIS YELLOW BARIATRIC POWDER'"),
 (122,"celulas_vermelhas_activating","Animação de células vermelhas; 'IT WORKS BY ACTIVATING'"),
 (124,"two_satiety_hormones","Animação; 'THE IMMEDIATE RELEASE OF TWO SATIETY HORMONES'"),
 (126,"glp1_gip_dormant","Moléculas GLP-1 e GIP; 'THAT WERE DORMANT IN YOUR BODY'"),
 (128,"seringa_synthetically_replicated","Seringa em close; 'THE SAME ONES THAT ARE SYNTHETICALLY AND DANGEROUSLY REPLICATED'"),
 (131,"medico_jaleco_medications","Médico de jaleco; 'BY MEDICATIONS'"),
 (132,"canetas_ozempic_mounjaro","Canetas de Ozempic e Mounjaro; 'LIKE OZEMPIC AND MOUNJARO'"),
 (134,"ania_nobody_is_talking_about","Dra. Ania; 'BUT HERE'S WHAT NOBODY IS TALKING ABOUT'"),
 (138,"ania_only_a_few_hours","Dra. Ania; 'ACTIVATES THESE HORMONES FOR ONLY A FEW HOURS'"),
 (141,"casal_bancada_correct_version","Casal na bancada com bicarbonato e vinagre; 'THE CORRECT VERSION KEEPS THESE HORMONES ACTIVE'"),
 (143,"adele_cozinha_bicarbonato","Adele (avatar) na cozinha com bicarbonato; '24 HOURS A DAY EVEN WHILE YOU SLEEP'"),
 (146,"ania_weight_doesnt_come_back","Dra. Ania; 'THAT'S WHY THE WEIGHT GOES AWAY AND DOESN'T COME BACK'"),
 (150,"antes_depois_if_i_can_do_it","Antes e depois 'If I can do it, you can do it'; 'YOUR BODY STARTS BURNING THE FAT STORED IN YOUR BELLY'"),
 (153,"antes_depois_arms_and_thighs","Antes e depois (rosa); 'ARMS AND THIGHS'"),
 (155,"24_hours_a_day","Lettering '24 HOURS A DAY'"),
 (156,"7_days_a_week","Lettering '7 DAYS A WEEK'"),
 (157,"mulher3_copos_two_sources","Mulher 3 (top branco) com dois copos e tigela; 'TWO SOURCES of fat and carbohydrate'"),
 (161,"chaleira_plain_water","Chaleira despejando água no copo; 'JUST PLAIN WATER'"),
 (163,"copos_fat_still_there","Copos; 'THE FAT IS STILL THERE'"),
 (166,"mulher3_dr_anias_baking","Mulher 3 com o frasco; 'NOW LET'S TEST DR. ANIA'S BAKING SODA WATER SHOT'"),
 (168,"despejando_shot_lets_pour","Despejando o shot no copo; 'LET'S POUR IT AND SEE WHAT HAPPENS'"),
 (171,"copo_is_melting","Copo com a gordura; 'IS MELTING. IT REALLY WORKS.'"),
 (174,"mulher3_all_the_unwanted_fat","Mulher 3 mexendo o copo; 'THIS BURNING ALL THE UNWANTED FAT FROM YOUR BODY'"),
 (176,"ania_tricking_your_metabolism","Dra. Ania; 'IT'S LIKE TRICKING YOUR METABOLISM INTO DOING EXACTLY WHAT YOU WANT'"),
 (180,"simple_natural","Cartela 'SIMPLE' / 'NATURAL'"),
 (182,"works_on_the_very_first_day","Barriga magra; 'WORKS ON THE VERY FIRST DAY'"),
 (184,"caixa_bicarbonato_one_spoon","Despejando bicarbonato na tigela; 'WITH JUST ONE SPOON A DAY'"),
 (186,"mulher_top_preto_replace_wardrobe","Mulher de top preto e jeans largo (celular); 'TO REPLACE YOUR ENTIRE WARDROBE'"),
 (188,"mulher_jeans_largo_in_a_week","Mulher com jeans largo; 'IN A WEEK AFTER ALL THE BUZZ'"),
 (190,"ania_celebrity_world","Dra. Ania; 'THIS BAKING SODA TRICK LEFT THE CELEBRITY WORLD'"),
 (191,"jennifer_aniston_celebrity","Jennifer Aniston em evento; 'THIS BAKING SODA TRICK LEFT THE CELEBRITY WORLD'"),
 (192,"rebel_wilson_made_its_way","Rebel Wilson com amiga; 'AND MADE ITS WAY TO YOU'"),
 (195,"121300_antes_depois","Antes e depois com '121,300'; 'IT HAS ALREADY HELPED OVER'"),
 (197,"men_and_woman_25_and_80","Lettering 'MEN AND WOMAN' / '25 AND 80'"),
 (200,"bandeiras_eua_canada","Bandeiras dos EUA e do Canadá; 'FROM THE UNITED STATES TO CANADA'"),
 (202,"anatomia_gordura_11_pounds","Corpo anatômico com gordura amarela; 'THE AUTOMATIC BURNING OF OVER 11 POUNDS OF FAT'"),
 (205,"every_10_days","Corpo anatômico; 'EVERY 10 DAYS'"),
 (207,"mulher_laptop_routine","Mulher no laptop; 'WITHOUT CHANGING A SINGLE SECOND OF THEIR ROUTINE'"),
 (210,"ania_works_for_anyone","Dra. Ania; 'ONCE AGAIN THAT THIS METHOD WORKS FOR ANYONE'"),
 (213,"doctor_jennifer_ashton_cartela","Cartela preta 'DOCTOR JENNIFER ASHTON'"),
 (214,"jen_ashton_e_ania_split","Dra. Jennifer Ashton (avatar) em cima e Dra. Ania embaixo (tela dividida); 'DOCTOR JENNIFER ASHTON'"),
 (218,"jen_ashton_lose_weight","Tela dividida; 'AND HOW IT CAN HELP YOU LOSE WEIGHT'"),
 (220,"jen_ashton_no_side_effects","Tela dividida; 'WITH NO SIDE EFFECTS'"),
 (221,"mae_loira_after_menopause","Mãe (loira, regata preta); 'AFTER MENOPAUSE'"),
 (224,"mae_bloated_heavy","Mãe; 'I FELT BLOATED HEAVY'"),
 (229,"mae_crazy_mom_routine","Mãe; 'BUT WITH MY CRAZY MOM ROUTINE I'"),
 (233,"mae_exercises_doctor_recommended","Mãe; 'OR DO THE EXERCISES MY DOCTOR RECOMMENDED'"),
 (236,"ruiva_espelho_ozempic_3_months","Mulher ruiva no espelho; 'I TRIED OZEMPIC FOR THREE MONTHS'"),
 (239,"mulher_nausea","Mulher com a mão na cabeça; 'I LOST WEIGHT BUT STOPPED BECAUSE OF THE NAUSEA'"),
 (241,"weight_came_back_double","Lettering 'WEIGHT CAME BACK DOUBLE'"),
 (243,"less_than_a_month","Lettering 'LESS THAN A MONTH'"),
 (245,"despejando_shot_amarelo_jarra","Despejando o shot amarelo na jarra com limões; 'DOCTOR ANIA'S BAKING SODA WATER SHOT'"),
 (247,"mulher_carro_cant_believe_it","Mulher loira no carro com copo; 'HONESTLY I STILL CAN'T BELIEVE IT'"),
 (251,"mae_38_pounds","Mãe; lettering '38 POUNDS'"),
 (255,"pizza_fridays","Pizza; 'I'M STILL EATING MY PIZZA ON FRIDAYS'"),
 (258,"hot_chocolate_morning","Chocolate quente com marshmallows; 'AND MY HOT CHOCOLATE IN THE MORNING'"),
 (262,"mae_people_deserve_to_know","Mãe; 'DOCTOR ANYA PEOPLE DESERVE TO KNOW ABOUT THIS METHOD'"),
 (268,"mae_it_can_work_for_anyone","Mãe; 'IT CAN WORK FOR ANYONE'"),
 (269,"ania_slap_in_the_face","Dra. Ania; 'WHAT YOU'RE ABOUT TO SEE IS A SLAP IN THE FACE TO'"),
 (271,"diets_tigela_vermelha","Tigela vermelha; lettering 'DIETS'"),
 (272,"workout_programs","Mulher treinando; lettering 'WORKOUT PROGRAMS'"),
 (274,"influencers_eat_like_rabbit","Homem de regata cozinhando; 'INFLUENCERS WHO SAY YOU LIKE NEED TO EAT'"),
 (277,"bbc_empire_state_yale_harvard","Página da BBC com vídeo da Dra. Ania; 'SCIENTIFICALLY PROVEN BY THE TOP RESEARCHERS AT YALE AND HARVARD'"),
 (282,"ania_cover_of_every_newspaper","Dra. Ania; 'THIS ISN'T ON THE COVER OF EVERY NEWSPAPER'"),
 (286,"cientista_jaleco_pharmaceutical","Cientista de jaleco; 'BECAUSE THE PHARMACEUTICAL INDUSTRY'"),
 (288,"microscopio_manipulating_market","Cientista no microscópio; 'HAS BEEN MANIPULATING THIS MARKET'"),
 (291,"ania_dependent_and_trapped","Dra. Ania; 'DEPENDENT AND TRAPPED IN LONG EXPENSIVE TREATMENTS'"),
 (294,"tigelas_vidro_step_by_step","Tigelas de vidro com mistura; 'ONCE YOU FOLLOW THIS STEP BY STEP'"),
 (297,"celulas_permanently_activate","Células; 'AND PERMANENTLY ACTIVATE'"),
 (298,"hormone_power","Lettering 'HORMONE POWER'"),
 (300,"barriga_gordura_no_matter_how_much","Barriga com gordura amarela; 'NO MATTER HOW MUCH YOU EAT'"),
 (302,"no_expensive_medications","Barriga magra; 'NO EXPENSIVE MEDICATIONS OR SURGERIES'"),
 (304,"ania_regardless_of_your_age","Dra. Ania; 'THIS WORKS REGARDLESS OF YOUR AGE, GENETICS OR WEIGHT HISTORY'"),
 (307,"tigela_amarela_invitation","Tigela com mistura amarela; 'SO HERE'S THE INVITATION I HAVE FOR YOU'"),
 (310,"are_you_willing_simple_shot","Tigela amarela; 'ARE YOU WILLING TO SEE HOW A SIMPLE SHOT OF'"),
 (311,"baking_soda_lettering_amarelo","Lettering 'BAKING SODA' sobre a mistura"),
 (313,"lemon_and_yellow_powder","Casal; lettering 'LEMON AND YELLOW PORDER'"),
 (315,"casal_lose_at_least","Casal na bancada; 'IS GOING TO MAKE YOU LOSE AT LEAST'"),
 (316,"9_pounds_next_week","Mulher no carro; lettering '9 POUNDS NEXT WEEK'"),
 (318,"eat_more_exercise_less","Mulher no carro; lettering 'EAT MORE EXERCISE LESS'"),
 (320,"ania_if_you_said_yes","Dra. Ania; 'IF YOU SAID YES GREAT'"),
 (322,"ania_smart_woman","Dra. Ania; 'I CAN ALREADY TELL YOU'RE A SMART WOMAN'"),
 (325,"ania_interview_with_oprah","Dra. Ania; 'FROM MY INTERVIEW WITH OPRAH'"),
 (326,"ania_oprah_despejando_bicarbonato","Dra. Ania e Oprah despejando bicarbonato na tigela; 'WHERE I EXPLAIN EXACTLY HOW TO PREPARE THIS SHOT'"),
 (330,"ania_pay_close_attention","Dra. Ania; 'THE RIGHT WAY PAY VERY CLOSE ATTENTION TO EVERY DETAIL'"),
 (332,"estudio_jenna_oprah_ania","Estúdio de TV ('Jenna') com Oprah e Dra. Ania no sofá (5:32, início do clipe)")]
def tosec(t): m,s=t.split(':'); return int(m)*60+int(s)
os.makedirs('trechos/frames',exist_ok=True)
for sec,slug,leg in PICKS:
    assert re.fullmatch(r'[a-z0-9_]+',slug),slug
    tgt=next((m for m in mb if tosec(m['inicio'])<=sec<=tosec(m['fim'])),None)
    if tgt is None: tgt=[m for m in mb if tosec(m['fim'])<sec][-1]; sec_ts=tosec(tgt['fim'])
    else: sec_ts=sec
    fn=f"t03_{slug}_00-{sec_ts//60:02d}-{sec_ts%60:02d}.jpg"
    Image.open(f'{W}/full/{sec:05d}.jpg').save(f'trechos/frames/{fn}',quality=88)
    tgt['prints'].append({"ts":f"{sec_ts//60}:{sec_ts%60:02d}","legenda":leg,"arquivo":fn})
bloco={"n":3,"titulo":"TRECHO 03 — 'SodaSlim 27/07' (Drive), LEAD 0:00 → 5:32 — Dra. Ania (avatar): o verdadeiro shot de água com bicarbonato da Oprah","inicio":"0:00","fim":"5:32","mini":mb,
 "fonte_trecho":"Vídeo 'SodaSlim 27/07.mp4' (Drive, 47:19 no total, 576x720 vertical), trecho 0:00 → 5:32. Áudio transcrito a partir de um arquivo de áudio da lead (o Drive devolveu 'Quota exceeded' ao servidor de transcrição). Avatares: Dra. Ania (blazer azul claro, bandeja com bicarbonato Arm & Hammer e limão, fundo de outono), Oprah Winfrey (jardim), Dra. Jennifer Ashton (tela dividida), Adele; depoimentos de mulher com bebê, mulher de regata preta, demonstração com copos e 'mãe' loira (montagem com outras mulheres). Correções de ASR: 'Dr. Anya' → Dra. Ania; 'COVID of every newspaper' → 'cover'; a frase cortada em 1:32 ('I didn't have to change anything about my…') atribuída à Mulher 2 e separada da fala da Dra. Ania; 'Hi, I'm Dr. Jennifer Ashton' atribuído à Dra. Jennifer Ashton; o trecho termina na entrada do clipe da entrevista com a Oprah (estúdio 'Jenna')."}
json.dump(bloco,open('trechos/t03_sodaslim_lead.json','w'),ensure_ascii=False,indent=1)
print('minis',len(mb),'falas',sum(len(m['falas']) for m in mb),'prints',sum(len(m['prints']) for m in mb))
