import json, re
from PIL import Image
S=json.load(open('VSL-Pipeline-Q05/sentences.json')); by={s['i']:s for s in S}
def ts(ms): s=ms//1000; return f"{s//60}:{s%60:02d}"
by[12]['text']="Descartes called it the seat of the soul, the Hindus called it the third eye, and in front of the Vatican, there's a giant statue of a pine cone that nobody can explain, because this gland is your direct connection to abundance."
V="VOZ DO CLIPE 'VAZADO' (homem de boné, vídeo caseiro)"; N="NARRADOR MASCARADO (capuz vermelho, máscara de caveira, mesa de madeira)"
G=[(V,[0,1]),(N,list(range(2,6))),(N,list(range(6,11))),(N,list(range(11,19))),(N,list(range(19,24)))]
PT=["Você viu este vídeo banido? O que mais eles estão escondendo da gente?",
 "Em 325, o Concílio de Niceia removeu dezenas de evangelhos da Bíblia. Em 391, o imperador romano mandou queimar a Biblioteca de Alexandria até o chão. Em 1945, começaram a colocar flúor na água que chega à sua casa. 3 acontecimentos, 16 séculos de distância, um único objetivo: apagar o segredo que separa as pessoas que atraem riqueza das pessoas que passam a vida inteira correndo atrás dela.",
 "Em 309 d.C., um pergaminho foi escondido dentro de um livro de orações. Ele mostrava um diagrama do cérebro humano com uma seta apontando para o centro e, ao lado da seta, uma única palavra em hebraico: Elohim, Deus. Esse pergaminho ficou trancado nos Arquivos Secretos do Vaticano por 1.700 anos. Só pesquisadores com mais de 75 anos podem entrar, e cada um só pode pedir 3 textos por dia. Um padre entrou, pediu 3 textos e encontrou o que nunca deveria ter encontrado.",
 "O centro do seu cérebro guarda uma glândula em forma de pinha, a pineal. Descartes a chamou de sede da alma, os hindus a chamaram de terceiro olho e, em frente ao Vaticano, existe uma estátua gigante de uma pinha que ninguém consegue explicar, porque esta glândula é a sua conexão direta com a abundância. Quem a ativa, recebe. Quem não ativa, passa a vida inteira pedindo. E é por isso que as famílias que controlam o dinheiro do mundo colocaram flúor na água, metais pesados na comida e calcificaram a sua glândula pineal. E você bebeu isso hoje de manhã. Uma população com a pineal desligada trabalha, obedece e nunca pergunta por que o dinheiro nunca chega. Se você já se perguntou por que faz tudo certo e nada muda, agora você sabe.",
 "O padre que descobriu tudo isso morreu em janeiro deste ano. Mas, antes de morrer, ele entregou a gravação completa a um único homem, um bilionário que usou este segredo para sair do nada e que agora decidiu colocar tudo na internet, mesmo sabendo que vão tentar derrubar. Nesta gravação, ele ensina um ritual de 11 minutos que reverte a calcificação e reativa a sua pineal esta noite. O vídeo está no botão abaixo. Assista antes que desapareça, porque, se por 2.000 anos eles queimaram bibliotecas, apagaram evangelhos e envenenaram a sua água só para você não saber disso, imagine o que este ritual pode fazer pela sua vida."]
PICKS=[(0,"clipe_vazado_cia","Abertura: lettering 'Leaked footage shows CIA agents being trained to activate the third eye.' sobre vídeo caseiro de homem de boné e óculos"),
 (2,"clipe_vazado_hiding","Mesmo clipe; 'What else are they hiding from us?'"),
 (3,"concilio_niceia_mascarado","Pintura do Concílio de Niceia (narrador mascarado no canto, capuz vermelho e máscara de caveira); 'in 325 the… Nicaea removed dozens of… from the Bible'"),
 (8,"biblioteca_alexandria_fogo","Biblioteca de Alexandria em chamas com o título 'The real reason the Library of Alexandria was burned, it wasn't what you think'; 'in 391 the Roman emperor'"),
 (11,"biblioteca_alexandria_interior","Interior da biblioteca; 'of Alexandria… to the ground'"),
 (13,"fluor_1945_pb","Foto em P&B de 1945 num jardim; 'in 1945 fluoride… being added'"),
 (16,"homem_chapeu_pb_agua","Homem de chapéu em P&B; 'comes into your'"),
 (17,"narrador_mascarado_mesa","Narrador mascarado sentado à mesa de madeira diante de cortina vermelha; 'three events… 16 centuries apart… one single goal'"),
 (21,"maos_luz_the_secret","Mãos com luz cósmica; 'the secret… that separates'"),
 (23,"mao_esfera_wealth","Mão segurando esfera de luz sobre grade digital; 'wealth'"),
 (26,"livro_antigo_309","Livro antigo iluminado por lamparina; 'in 309 AD… was hidden… a prayer book'"),
 (30,"pergaminho_diagrama_cerebro","Pergaminho com o diagrama do cérebro; 'a diagram… brain'"),
 (35,"pergaminho_elohim","Pergaminho à luz de vela; 'in Hebrew Elohim'"),
 (37,"arquivo_vaticano_idoso","Idoso pesquisando no arquivo; 'God that scroll stayed locked… secret archives'"),
 (40,"arquivo_1700_anos","Mesmo arquivo; 'for 1,700 years… only researchers over 75 years… are allowed in'"),
 (45,"narrador_three_texts","Narrador mascarado; 'and each one can only request… per day'"),
 (48,"padre_biblioteca","Padre lendo na biblioteca; 'a priest went in… three texts… and found what… never supposed'"),
 (52,"ilustracao_cerebro_center","Ilustração do cérebro; 'the center of… your brain'"),
 (54,"relevo_egipcio_shaped","Relevo egípcio dourado; 'shaped'"),
 (55,"olho_horus_pinha","Olho de Hórus e pinha; 'like a pine cone'"),
 (56,"colagem_pineal","Colagem sobre a pineal; 'the Pineal'"),
 (58,"seat_of_the_soul","Diagrama 'Third Eye — Thalamus — Eye of Horus'; 'seat of the soul'"),
 (59,"corte_cerebro_third_eye","Corte do cérebro com seta para a pineal; 'the third eye'"),
 (60,"pinha_vaticano","A Pinha de bronze do Vaticano; 'and in front of… the Vatican… statue of a pine… cone that nobody'"),
 (65,"pinha_connection_abundance","Pinha do Vaticano; 'this gland… connection… to abundance'"),
 (68,"narrador_who_activate","Narrador mascarado; 'who activate it… those who don't… spend… lives asking'"),
 (72,"piramide_familias","Pirâmide com olho e nomes de famílias (Astor, Rockefeller, DuPont, Kennedy, Rothschild…); 'the families who… the world's'"),
 (74,"esteira_carne_fluoride","Carne em esteira industrial; 'put fluoride… heavy metals… in the food and'"),
 (77,"pulverizacao_plantacao","Pulverização numa plantação; 'your pineal'"),
 (78,"narrador_drank_it","Narrador mascarado; 'and you drank it… this morning'"),
 (80,"ilustracao_ratos_shutdown","Ilustração de multidão de ratos trabalhando; 'with a shutdown… Pineal works… obeys and never… questions why'"),
 (85,"narrador_wondered_why","Narrador; 'wondered why… everything right… changes… now you know'"),
 (89,"ritual_encapuzados_cemiterio","Encapuzados em ritual num cemitério à noite; 'who discovered… in January… of this year but'"),
 (92,"padre_entrega_bilionario","Padre de batina apertando a mão de um homem na igreja; 'he… recording… man'"),
 (95,"narrador_who_used","Narrador; 'who used… to go from… and who has now… put everything… even knowing… try to take it'"),
 (101,"luz_floresta_11_minutos","Luz numa floresta à noite; 'down in this… he teaches an 11… minute ritual'"),
 (104,"meditacao_luz_reactivates","Pessoa meditando com luz; 'and reactivates… your pineal'"),
 (107,"meditacao_button_below","Meditação com setas vermelhas; 'the video is on… the button below'"),
 (109,"corpo_astral_disappears","Corpo astral flutuando no espaço; 'it disappears… because if'"),
 (111,"espaco_2000_anos","Túnel de estrelas; 'for 2,000 years… libraries'"),
 (113,"olho_cosmico_gospels","Olho cósmico; 'erased gospels'"),
 (117,"olho_arco_iris_for_your_life","Olho arco-íris em espiral; 'for your life'"),
 (119,"cartela_watch_the_video","Cartela final amarela 'Watch the video and learn how to open your third eye.' com setas vermelhas (1:58 → 2:10)")]
C=[]
for sp,idx in G:
    C.append({"spk":sp,"start":by[idx[0]]['start_ms'],"end":by[idx[-1]]['end_ms'],"en":' '.join(by[i]['text'] for i in idx)})
falas=[{"falante":c['spk'],"ts":ts(c['start']),"en":c['en'],"pt":p} for c,p in zip(C,PT)]
prints=[]
for s,sl,l in PICKS:
    assert re.fullmatch(r'[a-z0-9_]+',sl),sl
    arq=f"ad01_{sl}_00-{s//60:02d}-{s%60:02d}.jpg"
    Image.open(f'VSL-Pipeline-Q05/full/{s:05d}.jpg').convert('RGB').save(f'VSL-Pipeline-ADS11/frames/{arq}','JPEG',quality=88)
    prints.append({"ts":ts(s*1000),"legenda":l,"arquivo":arq})
doc={"titulo":"AD ESCALADO 04 — Terceiro olho: o pergaminho do Vaticano e a pineal calcificada — Transcrição EN + Tradução PT-BR + Prints",
 "fonte":"Fonte: 'AD ESCALADO 04.mp4' (Drive, mesma pasta dos ads do terceiro olho), vertical 9:16, 2:10 (fala até 1:58, depois cartela final). Transcrição: AssemblyAI (speaker labels), falantes conferidos pelos frames. Tradução fiel: nomes, datas e referências mantidos como falados. Formato diferente dos outros 4: narrador anônimo de capuz vermelho e máscara de caveira, sentado a uma mesa de madeira diante de uma cortina vermelha, ora em tela cheia, ora no canto sobre B-rolls (Concílio de Niceia, Biblioteca de Alexandria, flúor em 1945, pergaminho com o diagrama do cérebro e 'Elohim', arquivo do Vaticano, a Pinha, a pirâmide das famílias, ritual de encapuzados, o padre entregando a gravação ao bilionário). Legendas brancas com tarja vermelha. Abre com um clipe 'vazado' (lettering 'Leaked footage shows CIA agents being trained to activate the third eye.') e fecha com a cartela 'Watch the video and learn how to open your third eye.'",
 "nota_prints":"Minutagens: cada trecho traz o [m:ss] em que começa. Prints: frames dos momentos em que muda a cena, o lettering ou aparece o B-roll, com legenda descrevendo a imagem e o texto queimado no vídeo, nomeados ad01_descricao_HH-MM-SS.jpg na pasta frames/. Correção de ASR: 'a pine cone that no Nobody can explain' → 'that nobody can explain'.",
 "falantes":[V,N],"blocos":[{"n":1,"titulo":"AD ESCALADO 04 (2:10) — 3 eventos em 16 séculos para apagar o segredo da riqueza: o pergaminho 'Elohim', a pineal calcificada pelo flúor e o ritual de 11 minutos","inicio":"0:00","fim":ts(C[-1]['end']),"falas":falas,"prints":prints}]}
json.dump(doc,open('VSL-Pipeline-ADS11/doc.json','w'),ensure_ascii=False,indent=1)
print(len(falas),'trechos',len(prints),'prints')
for f in falas: print(f['ts'],round(len(f['pt'])/len(f['en']),2))
