"""MICROLEADS-10 fase 1: monta 10 blocos (1 por micro) a partir de sentences.json,
aplica correcoes de ASR, mapa de falantes e quebra em mini-blocos.
Saida: VSL-Pipeline-MICROLEADS-10/blocos_phase1.json + falas_en.txt"""
import json, os, re

W = os.path.dirname(os.path.abspath(__file__))
OUT = f'{W}/VSL-Pipeline-MICROLEADS-10'
os.makedirs(OUT, exist_ok=True)

GEM = 'GEMIDOS (áudio da cena)'
MICROS = [
 dict(id='05', nome='SodaHoney VSL B - 1081k - 12-10', dur=121,
      tema='O "médico dos astros do Pornhub e da Brazzers" e a receita com água oxigenada (gancho para a Bonnie Blue)',
      spk={'A': 'MÉDICO NARRADOR (avatar IA, scrub verde)'}, breaks=[6, 12]),
 dict(id='07', nome='Vigor Boost - 774k - 01-10', dur=42,
      tema='Johnny Sins (deepfake): o truque da gelatina de cavalo para os 100 primeiros',
      spk={'A': 'JOHNNY SINS (deepfake)'}, breaks=[]),
 dict(id='08', nome='RedHorse VSL A - 617k - 17-10', dur=50,
      tema='Atriz pornô na cozinha: a receita verdadeira da gelatina de cavalo (2 horas sem parar)',
      spk={'A': 'ATRIZ NARRADORA (avatar IA, cozinha, caixa de Jell-O)'}, breaks=[5]),
 dict(id='10', nome='JellyRock VSL A - 589k - 31-08', dur=188,
      tema='Garota do OnlyFans e o ménage + Joe Rogan e Stallone (deepfakes) + as 3 mentiras do Dr. Peter Attia',
      spk={'A': 'GAROTA DO ONLYFANS (avatar IA, cowgirl)', 'B': 'JOE ROGAN (deepfake, podcast)',
           'C': 'SYLVESTER STALLONE (deepfake)'},
      breaks=[5, 13, 17, 24, 30, 38, 49]),
 dict(id='11a', nome='JellyRock VSL B (parte a)', dur=111,
      tema='Esposa loira: o marido de 62 anos e a gelatina de cavalo (estudo de Harvard, +340%)',
      spk={'A': 'ESPOSA LOIRA (avatar IA, lingerie)'}, breaks=[9, 16]),
 dict(id='11b', nome='JellyRock VSL B (parte b)', dur=152,
      tema='A "médica" de óculos: ameaçada pela Big Pharma, as 3 mentiras sobre tamanho e o vídeo do Dr. Peter Attia',
      spk={'A': '"MÉDICA" DE ÓCULOS (avatar IA, jaleco aberto)', 'B': '"MÉDICA" DE ÓCULOS (avatar IA, jaleco aberto)',
           'C': 'DEPOIMENTO — CAUBÓI (avatar IA, bandeira dos EUA)'},
      breaks=[5, 19, 29, 43]),
 dict(id='13', nome='Honeyfil Male VSL A - 450k - 26-10', dur=37,
      tema='Mulher madura e o homem de 70 anos: o truque do mel no banho (Fundação Elon Musk)',
      spk={'A': 'MULHER MADURA LOIRA (avatar IA)'}, breaks=[]),
 dict(id='14', nome='Honeyfil Male VSL B - 450k - 26-10', dur=30,
      tema='Loira de boné: o truque do mel no banho dos atores pornô + Joe Rogan (carro do Elon explodido)',
      spk={'A': 'LOIRA DE BONÉ (avatar IA)', 'B': 'JOE ROGAN (deepfake, clipe)'}, breaks=[]),
 dict(id='15', nome='Honey Peak - 446k - 31-08', dur=174,
      tema='"Dra. Annika Ackerman" (deepfake de urologista): o truque da masturbação com mel e a confissão da ninfomaníaca',
      spk={'A': 'DRA. ANNIKA ACKERMAN (deepfake, urologista)', 'B': GEM},
      breaks=[7, 12, 17, 22, 31]),
 dict(id='18', nome='SodaPeak VSL B - 305k - 17-10', dur=117,
      tema='Dan Bilzerian (deepfake) na sauna: bicarbonato + sal + mel e as 50 mulheres',
      spk={'A': 'DAN BILZERIAN (deepfake, sauna)'}, breaks=[5, 13, 18, 31],
      over={9: GEM, 11: GEM}),
]

# junções (indice i absorve i+1) e trocas de texto
JOIN = {'10': [17, 21, 40, 45], '11b': [24, 30, 49], '15': [0], '18': [31]}
FIX = {
 '10': {41: lambda t: t.replace('horse gelatine', 'horse gelatin')},
 '11a': {19: lambda t: t.replace('gelatin, He', 'gelatin, he')},
 '11b': {40: lambda t: t.replace('make Make her', 'make her')},
 '15': {7: lambda t: t.replace('activates It activates', 'activates')},
}

def ts(sec):
    return f'{sec // 60}:{sec % 60:02d}'

def load(mid):
    s = json.load(open(f'{W}/VSL-Pipeline-MICRO-{mid}/sentences.json'))
    rows = [dict(i=x['i'], spk=x['speaker'], a=x['start_ms'], b=x['end_ms'], t=x['text']) for x in s]
    for i, f in FIX.get(mid, {}).items():
        rows[i]['t'] = f(rows[i]['t'])
    if mid == '10':  # 15 = fim da fala do Rogan + inicio do Stallone
        r = rows[15]
        rows[15] = dict(i=15, spk='B', a=r['a'], b=65216, t='She had already come like 3...')
        rows.insert(16, dict(i=15.5, spk='C', a=65216, b=r['b'], t=r['t'].split('like 3 ', 1)[1]))
    for i in sorted(JOIN.get(mid, []), reverse=True):
        k = next(j for j, r in enumerate(rows) if r['i'] == i)
        rows[k]['t'] += ' ' + rows[k + 1]['t']
        rows[k]['b'] = rows[k + 1]['b']
        del rows[k + 1]
    return rows

blocos, lines, falantes = [], [], []
for n, M in enumerate(MICROS, 1):
    rows = load(M['id'])
    over = M.get('over', {})
    for r in rows:
        r['f'] = over.get(r['i'], M['spk'][r['spk']])
        if r['f'] not in falantes:
            falantes.append(r['f'])
    br = M['breaks']
    groups, cur = [], []
    for r in rows:
        if cur and r['i'] in br:
            groups.append(cur); cur = []
        cur.append(r)
    groups.append(cur)
    minis = []
    for k, g in enumerate(groups):
        ini = 0 if k == 0 else g[0]['a'] // 1000
        fim = (groups[k + 1][0]['a'] // 1000 - 1) if k + 1 < len(groups) else M['dur']
        falas = []
        for r in g:
            if falas and falas[-1]['falante'] == r['f'] and len(falas[-1]['en'].split()) < 90:
                falas[-1]['en'] += ' ' + r['t']
            else:
                falas.append(dict(falante=r['f'], en=r['t'], pt='', _a=r['a'] // 1000))
        minis.append(dict(inicio=ts(ini), fim=ts(fim), prints=[], falas=falas))
    titulo = f"MICRO {M['id'].upper()} — '{M['nome']}' (Drive, {ts(M['dur'])}) — {M['tema']}"
    blocos.append(dict(n=n, titulo=titulo, inicio='0:00', fim=ts(M['dur']), mini=minis, _id=M['id']))
    for k, m in enumerate(minis, 1):
        for j, f in enumerate(m['falas'], 1):
            lines.append(f"### {n}.{k}.{j} [{ts(f['_a'])}] {f['falante']}\n{f['en']}\n")

json.dump(dict(blocos=blocos, falantes=falantes), open(f'{OUT}/blocos_phase1.json', 'w'), ensure_ascii=False, indent=1)
open(f'{OUT}/falas_en.txt', 'w').write('\n'.join(lines))
print(len(lines), 'falas;', sum(len(l.split()) for l in lines), 'palavras (c/ headers)')
for b in blocos:
    print(b['n'], b['_id'], [(m['inicio'], m['fim'], len(m['falas'])) for m in b['mini']])
