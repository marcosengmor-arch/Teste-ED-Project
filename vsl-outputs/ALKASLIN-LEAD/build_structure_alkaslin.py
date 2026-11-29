import json, re, os
from PIL import Image
W='VSL-Pipeline-T05'
S=json.load(open(f'{W}/sentences.json')); by={s['i']:s for s in S}
fix={10:"That's when America's leading authority on weight loss, Dr. Ania Jastreboff, sat me down and explained something no one had ever told me.",11:None,
     14:"And that's when she taught me this.",
     19:"After just 45 days drinking it every morning, I went from 237 pounds down to 181.",
     29:"They're on this. For over a year, this recipe was a privilege reserved for Hollywood's elite.",
     32:"So I went on Today with Dr. Ania, and we broke down the whole recipe on live TV, exactly how to make this baking soda shot at home using ingredients that cost you less than a dollar a day.",33:None}
for i,t in fix.items():
    if t is None: del by[i]
    else: by[i]['text']=t
OPR="OPRAH WINFREY (avatar, blusa branca, cozinha com bicarbonato Arm & Hammer)"
def tsd(ms): s=int(ms//1000); return f"{s//60}:{s%60:02d}"
BL=[("ABERTURA E PROMESSA: a caixinha de bicarbonato que fez o que $1.500 por mês de Ozempic não fez (56 libras em 45 dias)",[(0,3,"0:00","0:25")]),
    ("A HISTÓRIA: 40 anos tentando tudo, as injeções e o rebote",[(4,9,"0:26","0:44")]),
    ("O MECANISMO: Dra. Ania Jastreboff, GLP-1 e GIP adormecidos, a receita que limpa o intestino e acorda os hormônios",[(10,15,"0:45","1:10"),(16,18,"1:11","1:31")]),
    ("A PROVA: de 237 para 181 libras, do tamanho 18 ao 10, aos 72 anos, sem rebote",[(19,26,"1:32","1:59")]),
    ("CELEBRIDADES E O TODAY: o segredo da elite de Hollywood e a receita revelada ao vivo",[(27,33,"2:00","2:31")]),
    ("URGÊNCIA: 'você teve sorte', Big Pharma e os $50 bilhões, o vídeo derrubado 3 vezes",[(34,39,"2:32","2:56")])]
PT={(1,1):"Esta caixinha de bicarbonato de sódio fez o que $1.500 por mês de Ozempic não conseguiu. Ela me ajudou a perder 56 libras em 45 dias. E, desta vez, de fato mantê-las longe. Então pegue uma caneta, porque hoje eu vou te ensinar exatamente como fazer este shot de bicarbonato em casa, para você perder até 1 libra por dia, sem dieta, sem exercício e sem injeções caras.",
    (2,1):"Agora escuta, eu sei que isso parece bom demais para ser verdade. Por 40 anos, eu tentei de tudo. Toda dieta, todo programa, toda pílula. Depois eu fiz as injeções, Ozempic, Mounjaro, tudo. E sim, eu perdi o peso, mas no momento em que parei, voltou tudo. Cada libra, e mais um pouco.",
    (3,1):"Foi aí que a maior autoridade dos Estados Unidos em emagrecimento, a Dra. Ania Jastreboff, sentou comigo e me explicou uma coisa que ninguém nunca tinha me dito. Que o meu corpo já produz sozinho os hormônios que esses remédios substituem, o GLP-1 e o GIP. Você só precisa acordá-los de novo. E foi aí que ela me ensinou isto. Uma receita simples de bicarbonato misturado com água e 2 ingredientes que já estão na sua despensa.",
    (3,2):"Ela funciona limpando anos de acúmulo tóxico no seu intestino, o mesmo acúmulo que impede os seus hormônios de queima de gordura de funcionarem, para começo de conversa. Então, em vez de injetar hormônios sintéticos de fora para dentro, esta receita acorda os verdadeiros de dentro para fora. Sem receitas de $1.000, sem efeitos colaterais.",
    (4,1):"Depois de só 45 dias tomando toda manhã, eu fui de 237 libras para 181. As minhas roupas tamanho 18? Tive que dar todas. Eu voltei a vestir tamanho 10. Mas a melhor parte? Diferente da injeção, nem uma única libra voltou. Eu passei 40 anos brigando com o meu corpo, e aqui estou eu, aos 72, na melhor forma da minha vida. É por isso que estou compartilhando isto.",
    (5,1):"As mulheres que você vê nos tapetes vermelhos, aquelas que de repente parecem 20 anos mais jovens? Muitas delas não estão mais no Ozempic. Elas estão nisto. Por mais de um ano, esta receita foi um privilégio reservado à elite de Hollywood. Ninguém mais. Mas eu cansei de ver mulheres se culpando por algo que nunca foi culpa delas. Então eu fui ao Today com a Dra. Ania, e nós destrinchamos a receita inteira ao vivo na TV, exatamente como fazer este shot de bicarbonato em casa usando ingredientes que custam menos de um dólar por dia.",
    (6,1):"Se este vídeo está aparecendo para você agora, você teve sorte. A Big Pharma está faturando $50 bilhões por ano com injeções para emagrecer. Uma receita natural que custa menos de um dólar e funciona melhor do que os remédios deles? Isso é ruim para os negócios. Eles já tentaram derrubar este vídeo 3 vezes só nesta semana. Então assista agora, antes que eles tirem do ar de vez."}
PICKS=[(0,"oprah_caixa_bicarbonato_abertura","Abertura: Oprah (avatar, óculos, blusa branca) segurando a caixa de bicarbonato Arm & Hammer; legenda 'This little box of baking soda'"),
 (3,"oprah_1500_dolares","Oprah com a caixa; 'fifteen hundred dollars a month'"),
 (5,"oprah_ozempic_couldnt","Oprah; 'in Ozempic couldn't'"),
 (6,"oprah_antes_depois_56_pounds","Oprah antes (blusa magenta, microfone) e depois (vestido verde); '56 pounds in 45 days'"),
 (11,"oprah_keep_them_off","Oprah com a caixa; 'And this time, actually keep them off'"),
 (13,"oprah_grab_a_pen","Oprah; 'So grab a pen'"),
 (17,"oprah_baking_soda_shot_at_home","Oprah; 'make this baking soda shot at home'"),
 (19,"antes_depois_mulher_one_pound_a_day","Mulher antes e depois (saia preta e casaco vinho); 'up to one pound a day'"),
 (21,"mulher_copo_without_dieting","Mulher loira de preto preparando o copo na cozinha; 'without dieting'"),
 (23,"mulher_copo_without_exercise","Mulher com o copo; 'without exercise'"),
 (24,"mulher_bebendo_expensive_injections","Mulher bebendo o shot; 'and without expensive injections'"),
 (27,"oprah_too_good_to_be_true","Oprah; 'I know this sounds too good to be true'"),
 (29,"oprah_vermelho_40_years","Oprah de vermelho (mais gorda); 'For 40 years, I tried everything'"),
 (32,"oprah_laranja_every_diet","Oprah de laranja; 'Every diet, every program, every pill'"),
 (35,"oprah_roxo_tapete_injections","Oprah de roxo no tapete vermelho; 'Then I did the injections: Ozempic, Mounjaro, all of it'"),
 (40,"oprah_i_lost_the_weight","Oprah; 'And yeah, I lost the weight… I stopped?'"),
 (43,"oprah_bege_it_all_came_back","Oprah de bege (mais gorda); 'It all came back. Every pound. Plus more.'"),
 (46,"oprah_americas_leading_authority","Oprah; 'That's when America's leading authority on weight loss, Dr.'"),
 (49,"dra_ania_e_oprah_jardim","Dra. Ania Jastreboff (jaleco azul claro) e Oprah no jardim; 'Ania Jastreboff sat me down'"),
 (52,"ania_oprah_no_one_had_told_me","Ania e Oprah de mãos dadas; 'and explained something no one had ever told me…'"),
 (54,"oprah_my_body_already_makes","Oprah; 'That my body already makes the hormones those drugs replace'"),
 (59,"intestino_glp1_gip","Ilustração do intestino com bolinhas GLP-1 e GIP; 'GLP-1 and GIP'"),
 (61,"oprah_wake_them_back_up","Oprah; 'You just have to wake them back up'"),
 (63,"oprah_when_she_taught_me","Oprah; 'And that's when she taught me this'"),
 (65,"oprah_bancada_simple_baking_soda","Oprah na bancada com a caixa de bicarbonato e o copo; 'A simple baking soda recipe'"),
 (69,"oprah_two_ingredients_pantry","Oprah; 'and two ingredients already in your pantry'"),
 (71,"mulher_bebendo_intestino_verde","Mulher bebendo com intestino verde desenhado no suéter; 'It works by cleaning out'"),
 (73,"intestino_toxic_buildup","Intestino marrom (acúmulo tóxico); 'years of toxic buildup in your gut'"),
 (75,"intestino_rosa_limpo","Intestino rosa (limpo)"),
 (77,"oprah_blocking_fat_burning","Oprah; 'the same buildup blocking your fat-burning hormones'"),
 (81,"caneta_ozempic_injecting","Caneta de Ozempic na mão; 'So instead of injecting synthetic hormones from the outside'"),
 (85,"intestino_glp1_wakes_up","Intestino com GLP-1 em azul; 'this recipe wakes up the real ones'"),
 (88,"intestino_from_the_inside","Intestino com GLP-1; 'from the inside'"),
 (89,"luva_po_no_1000_prescriptions","Mão de luva despejando pó no copo; 'No thousand-dollar prescriptions'"),
 (91,"copo_mexendo_no_side_effects","Copo sendo mexido; 'No side effects'"),
 (93,"oprah_after_45_days","Oprah; 'After just 45 days every morning'"),
 (96,"oprah_magenta_237","Oprah de magenta (mais gorda); 'I went from two hundred and thirty-seven pounds down'"),
 (99,"oprah_verde_181","Oprah de verde no tapete vermelho; 'to one eighty-one'"),
 (101,"oprah_amarelo_size_18","Oprah de amarelo (Hollywood Reporter); 'My size 18 clothes?'"),
 (103,"oprah_listrado_give_them_away","Oprah de suéter listrado em palco; 'I had to give them all away'"),
 (105,"oprah_back_in_size_10","Oprah; 'I'm back in a size 10'"),
 (107,"oprah_but_the_best_part","Oprah na bancada; 'But the best part?'"),
 (109,"oprah_not_a_single_pound","Oprah; 'not a single pound came back'"),
 (112,"oprah_pb_40_years_fighting","Oprah em P&B com microfone; 'I spent 40 years fighting my body'"),
 (115,"oprah_roxo_paetes_at_72","Oprah de vestido roxo de paetês; 'And here I am at 72, in the best shape of my life'"),
 (119,"oprah_im_sharing_this","Oprah; 'That's why I'm sharing this'"),
 (120,"tapete_vermelho_the_women","Mulher de vestido de couro preto no tapete vermelho; 'The women you see on red carpets'"),
 (123,"tapete_20_years_younger","Mulher no tapete vermelho; 'the ones who suddenly look 20 years younger?'"),
 (125,"kelly_clarkson_not_on_ozempic","Kelly Clarkson (avatar) no sofá; 'A lot of them aren't on Ozempic anymore. They're on this.'"),
 (128,"oprah_for_over_a_year","Oprah na bancada; 'For over a year, this recipe was a privilege'"),
 (132,"oprah_hollywoods_elite","Oprah; 'reserved for Hollywood's elite. Nobody else.'"),
 (136,"oprah_blame_themselves","Oprah; 'watching women blame themselves for something that was never their fault'"),
 (140,"today_jenna_sheinelle_oprah_ania","Estúdio do Today ('Jenna & Sheinelle') com Oprah e a Dra. Ania no sofá; 'So I went on Today with Dr. Ania'"),
 (143,"today_whole_recipe_live_tv","Estúdio do Today; 'and we broke down the whole recipe on live TV'"),
 (146,"ania_jaleco_preparando_shot","Dra. Ania de jaleco branco preparando o shot com pote 'BAKING SODA'; 'make this baking soda shot at home'"),
 (149,"caixa_arm_hammer_tigela","Caixa Arm & Hammer e tigela verde; 'using ingredients'"),
 (150,"tigela_less_than_a_dollar","Tigela com bicarbonato; 'that cost you less than a dollar a day'"),
 (152,"oprah_if_this_video","Oprah; 'If this video is showing up for you right now'"),
 (155,"oprah_you_got_lucky","Oprah; 'you got lucky'"),
 (156,"jornal_big_pharma_150bn","Telejornal: apresentador com 'GLOBAL MARKET AT $150BN IN 2035'; 'Big Pharma is making fifty billion dollars a year'"),
 (160,"caixa_mounjaro_injections","Caixa de Mounjaro na mão; 'loss injections'"),
 (161,"copo_natural_recipe","Colher de bicarbonato no copo d'água; 'A natural recipe that costs less than a dollar'"),
 (164,"antes_depois_better_than_drugs","Mulher antes e depois (camiseta vinho); 'better than their drugs?'"),
 (166,"oprah_bad_for_business","Oprah; 'That's bad for business'"),
 (169,"oprah_take_this_video_down","Oprah; 'They've already tried to take this video down three times this week alone'"),
 (172,"oprah_watch_it_now","Oprah; 'So watch it now'"),
 (174,"oprah_before_they_shut","Oprah; 'before they shut it down for good'"),
 (176,"estudio_oprah_jenna_sheinelle","Estúdio 'OPRAH' / 'Jenna & Sheinelle' (2:56, início do clipe do Today)")]
def tosec(t): m,s=t.split(':'); return int(m)*60+int(s)
blocos=[]
for n,(tit,ms) in enumerate(BL,1):
    mb=[]
    for k,(a,z,ia,iz) in enumerate(ms,1):
        en=' '.join(by[i]['text'] for i in sorted(by) if a<=i<=z)
        mb.append({"inicio":ia,"fim":iz,"prints":[],"falas":[{"falante":OPR,"en":en,"pt":PT[(n,k)]}]})
    blocos.append({"n":n,"titulo":tit,"inicio":mb[0]['inicio'],"fim":mb[-1]['fim'],"mini":mb})
os.makedirs(f'{W}/frames',exist_ok=True)
for f in os.listdir(f'{W}/frames'): os.remove(f'{W}/frames/{f}')
allm=[(b['n'],m) for b in blocos for m in b['mini']]
for sec,slug,leg in PICKS:
    assert re.fullmatch(r'[a-z0-9_]+',slug),slug
    hit=[(n,m) for n,m in allm if tosec(m['inicio'])<=sec<=tosec(m['fim'])]
    if hit: n,m=hit[0]; ts=sec
    else:
        n,m=[(n,m) for n,m in allm if tosec(m['fim'])<sec][-1]; ts=tosec(m['fim'])
    fn=f"b{n:02d}_{slug}_00-{ts//60:02d}-{ts%60:02d}.jpg"
    Image.open(f'{W}/full/{sec:05d}.jpg').save(f'{W}/frames/{fn}',quality=88)
    m['prints'].append({"ts":f"{ts//60}:{ts%60:02d}","legenda":leg,"arquivo":fn})
doc={"titulo":"ALKASLIN — LEAD (0:00 → 2:56) — Transcrição EN + Tradução PT-BR + Prints",
 "fonte":"Fonte: 'AlkaSlin 17/10' (Drive, 51:07 no total, 576x720 vertical), extraído só o trecho 0:00 → 2:56 a pedido. Transcrição: AssemblyAI. Tradução fiel: nomes, marcas, valores em dólares, libras e tamanhos dos EUA mantidos como falados. Formato: monólogo da Oprah (avatar, blusa branca, óculos, cozinha com caixa de bicarbonato Arm & Hammer e copo d'água) sobre b-roll de fotos reais dela em eventos, antes e depois de outras mulheres, ilustrações do intestino com GLP-1/GIP, a Dra. Ania Jastreboff (avatar, jaleco) e o estúdio do Today ('Jenna & Sheinelle'). Única falante no trecho.",
 "nota_prints":"Timing: cada mini-bloco traz o intervalo x → y em que a fala acontece no vídeo. Prints: frames dos momentos mais importantes (legendas-chave, provas, antes e depois, mecanismo, CTA), nomeados bNN_descricao_HH-MM-SS.jpg na pasta frames/.",
 "correcoes_asr":"'Dr.' + 'Ania Jastreboff' unidos; 'Anya' → Ania; 'every I went' completado com a legenda ('every morning,'); 'They're on this For over a year' separado em duas frases. Observação: mesma promessa e mesma médica do pré-lead da VSL ALKAMELT (Oprah, 56 libras em 45 dias, Dra. Ania Jastreboff, ida ao Today), aqui com a Oprah como narradora em primeira pessoa e o vídeo termina na entrada do clipe do Today (2:56).",
 "falantes":[OPR],"frames_dir":f"{W}/frames","img_width_in":2.35,"blocos":blocos}
json.dump(doc,open(f'{W}/doc.json','w'),ensure_ascii=False,indent=1)
print(len(blocos),'blocos',sum(len(b['mini']) for b in blocos),'minis',sum(len(m['prints']) for b in blocos for m in b['mini']),'prints')
for b in blocos:
    for m in b['mini']:
        for f in m['falas']:
            r=len(f['pt'])/len(f['en']); print(b['n'],m['inicio'],round(r,2))
