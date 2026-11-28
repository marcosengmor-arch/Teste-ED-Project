import json, re, os
from PIL import Image
W='VSL-Pipeline-MOUNJA'
S=json.load(open(f'{W}/sentences.json')); by={s['i']:s for s in S}
fix={4:"Most of these gelatin recipes are being taught the wrong way on purpose, just to take you to a long video and sell you flour capsules at the end.",
     10:"And no, I'm… In fact, when you use the correct gelatin recipe, there's no need for any diet at all."}
for i,t in fix.items(): by[i]['text']=t
JIL="JILLIAN MICHAELS (avatar, podcast 'REAL with Jillian Michaels')"; ENT="VOZ DA ENTREVISTADORA (mulher em P&B)"
def tsd(ms): s=int(ms//1000); return f"{s//60}:{s%60:02d}"
minis=[(list(range(0,5)),"0:00","0:20"),(list(range(5,8)),"0:21","0:49"),(list(range(8,14)),"0:50","1:18")]
pt={0:"Esqueça tudo o que você viu e ouviu sobre o truque da gelatina na internet. Centenas de mulheres vêm me mandando mensagens nas últimas semanas com a mesma frustração. Elas estão testando receitas que viram no Facebook e no TikTok e não estão perdendo peso nenhum. E a explicação é simples. A maioria dessas receitas de gelatina está sendo ensinada do jeito errado de propósito, só para te levar a um vídeo longo e te vender cápsulas de farinha no final.",
    1:"Quando é preparada do jeito certo, com os ingredientes corretos, a gelatina pode transformar de verdade o seu corpo e te ajudar a perder pelo menos 14 libras em só 10 dias. Isso acontece porque a gelatina contém naturalmente 2 aminoácidos poderosos, a glicina e a prolina, que agem como sinais bioquímicos que apoiam a ativação natural do GLP-1 e do GIP no corpo. Mas, para isso funcionar de verdade, a gelatina precisa ser combinada com 3 ingredientes caseiros específicos que, até agora, ninguém mostrou nos vídeos que circulam na internet.",
    2:"Mas, doutora, quais são esses ingredientes?",
    3:"No episódio de hoje, eu vou revelar exatamente como isso funciona, mostrar o que nunca aparece nesses vídeos da internet e te guiar pelo passo a passo da receita de verdade. E não, eu… Na verdade, quando você usa a receita correta da gelatina, não precisa de dieta nenhuma. Você pode continuar curtindo as comidas de que gosta, sem culpa. Senhoras, peguem papel e caneta e anotem esta receita da gelatina. Porque, se esta mistura de 4 ingredientes não te fizer emagrecer, nem dieta nem exercício vão fazer."}
mb=[]; k=0
for idx,a,z in minis:
    falas=[]
    for i in idx:
        sp=ENT if i==8 else JIL
        if falas and falas[-1]['falante']==sp: falas[-1]['en']+=' '+by[i]['text']
        else: falas.append({"falante":sp,"en":by[i]['text'],"pt":""})
    for f in falas: f['pt']=pt[k]; k+=1
    mb.append({"inicio":a,"fim":z,"prints":[],"falas":falas})
PICKS=[(0,"jillian_forget_everything","Abertura: Jillian Michaels (avatar, jaqueta de couro, microfone) no cenário 'REAL with Jillian Michaels', com b-roll de gelatina no canto; legenda 'forget everything'"),
 (2,"gelatina_colorida_tigela","B-roll: tigela com cubos de gelatina colorida; 'and heard about the gelatin trick'"),
 (4,"prints_comentarios_frustracao","Prints de comentários ('why is no one telling the truth about this gelatin trick thing', 'wasted my money buying that expensive gelatin trick'); 'hundreds of women have been sending'"),
 (7,"broll_gelatina_cubos_limao","B-roll: cubos de gelatina, pó e copo com limão; 'recipes they saw on'"),
 (9,"logos_facebook_tiktok","Logos do Facebook e do TikTok sobre o b-roll; 'Facebook and TikTok'"),
 (12,"tela_preta_explanation","Tela preta; 'and the explanation is simple'"),
 (14,"jillian_recipes_wrong_way","Jillian; 'most of these gelatin recipes are being taught the wrong way'"),
 (18,"jillian_long_video","Jillian; 'just to take you to a long video'"),
 (21,"panela_interrogacao_prepared","Panela com interrogação; 'when it's prepared the right way'"),
 (23,"interrogacao_correct_ingredients","Panela com interrogação; 'with the correct ingredients'"),
 (25,"mulher_asiatica_top_preto","Mulher de top preto em PIP; 'gelatin can truly transform your body'"),
 (27,"lettering_14_pounds_in","Lettering '14 POUNDS IN' sobre a mulher de top preto"),
 (28,"lettering_14_pounds_just_10_days","Lettering '14 POUNDS IN JUST 10 DAYS'"),
 (30,"gelatina_po_mao","Pó de gelatina na mão; 'because gelatin naturally contains'"),
 (31,"copo_limao_bicarbonato","Copo com limão e caixa de bicarbonato; 'two powerful amino acids'"),
 (34,"jillian_glycine_proline","Jillian com lettering amarelo; 'glycine and proline'"),
 (35,"cerebro_3d_act_as","Cérebro 3D azul; 'act as biochemical signals'"),
 (37,"cerebro_3d_natural_activation","Cérebro 3D; 'the natural activation of GLP-1 and GIP'"),
 (42,"glitch_gelatin_needs","Glitch magenta na tela; 'gelatin needs to be combined'"),
 (43,"despejando_creme_gelatina_vermelha","Despejando creme na gelatina vermelha; 'combined with three specific homemade ingredients'"),
 (46,"creme_gelatina_that_no_one","Creme sobre a gelatina vermelha; 'that until now no one has shown'"),
 (49,"jillian_videos_circulating","Jillian; 'in the videos circulating online'"),
 (50,"jillian_pb_but_doctor","Jillian em P&B com moldura de TV; 'but doctor, which ingredients are those?'"),
 (52,"jillian_on_todays_episode","Jillian; 'on today's episode I'm going to reveal exactly how this works'"),
 (57,"fundo_grade_step_by_step","Fundo preto com grade; 'and walk you through the step by step of the real recipe'"),
 (60,"mulher_pb_x_vermelho_no_diet","Mulher cansada à mesa em P&B com X vermelho; 'and no... there's no need for any diet at all'"),
 (64,"panela_gelatina_correct_gelatin","Panela com gelatina no fogo; 'when you use the correct gelatin recipe'"),
 (66,"mulher_cozinha_salada_need_for","Mulher entediada diante da salada; 'there's no need for any diet at all'"),
 (68,"jillian_keep_enjoying","Jillian; 'you can keep enjoying the foods you like without guilt'"),
 (70,"jillian_ladies_grab_pen","Jillian; 'ladies, grab paper and pen'"),
 (73,"panela_gelatina_because","Panela com gelatina; 'because if this mixture of 4 ingredients'"),
 (74,"despejando_gelatina_forma_mixture_of","Despejando a gelatina amarela na forma; 'mixture of 4 ingredients doesn't make you lose weight'"),
 (76,"forma_gelatina_amarela_weight","Forma com gelatina amarela; 'weight, not even diets and exercise will'"),
 (78,"jillian_exercise_will","Jillian; 'exercise will' (fim do trecho)")]
def tosec(t): m,s=t.split(':'); return int(m)*60+int(s)
os.makedirs('trechos/frames',exist_ok=True)
for sec,slug,leg in PICKS:
    assert re.fullmatch(r'[a-z0-9_]+',slug),slug
    tgt=next((m for m in mb if tosec(m['inicio'])<=sec<=tosec(m['fim'])),None)
    if tgt is None: tgt=[m for m in mb if tosec(m['fim'])<sec][-1]; sec_ts=tosec(tgt['fim'])
    else: sec_ts=sec
    fn=f"t01_{slug}_00-{sec_ts//60:02d}-{sec_ts%60:02d}.jpg"
    Image.open(f'{W}/full/{sec:05d}.jpg').save(f'trechos/frames/{fn}',quality=88)
    tgt['prints'].append({"ts":f"{sec_ts//60}:{sec_ts%60:02d}","legenda":leg,"arquivo":fn})
bloco={"n":1,"titulo":"TRECHO 01 — 'Mounja gummy 08-03' (Drive), LEAD 0:00 → 1:18 — Jillian Michaels (avatar) e o truque da gelatina ensinado errado de propósito","inicio":"0:00","fim":"1:18","mini":mb,
 "fonte_trecho":"Vídeo 'Mounja gummy 08-03.mp4' (Drive, 1:18:52 no total, 1280x720 horizontal), trecho 0:00 → 1:18. Cenário do podcast 'REAL with Jillian Michaels' (avatar). Ao 0:50 entra uma voz feminina perguntando 'But doctor, which ingredients are those?' sobre a imagem da Jillian em P&B. Correções de ASR: 'flower capsules' → 'flour capsules' (cápsulas de farinha); 'And no, I'm In fact' pontuado como corte ('And no, I'm… In fact')."}
json.dump(bloco,open('trechos/t01_mounja_lead.json','w'),ensure_ascii=False,indent=1)
print('minis',len(mb),'falas',sum(len(m['falas']) for m in mb),'prints',sum(len(m['prints']) for m in mb))
