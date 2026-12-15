"""MICROLEADS-10 fase 2: junta traduções, aplica correções pontuais, coloca prints
(frames não explícitos, alguns recortados) e cenas explícitas só em texto; grava doc.json."""
import json, os, re, sys, shutil
from PIL import Image

W = os.path.dirname(os.path.abspath(__file__))
D = f'{W}/VSL-Pipeline-MICROLEADS-10'
sys.path.insert(0, D)
from picks_micros import PICKS, CENAS

ph = json.load(open(f'{D}/blocos_phase1.json'))
blocos, falantes = ph['blocos'], ph['falantes']

# traduções
pt = {}
for f in ('traducao_p1.txt', 'traducao_p2.txt'):
    for m in re.finditer(r'^### (\d+\.\d+\.\d+) \[[^\]]*\] [^\n]*\n(.*?)(?=^### |\Z)', open(f'{D}/{f}').read(), re.S | re.M):
        pt[m.group(1)] = m.group(2).strip()
for b in blocos:
    for k, m in enumerate(b['mini'], 1):
        for j, fa in enumerate(m['falas'], 1):
            fa['pt'] = pt[f"{b['n']}.{k}.{j}"]
            fa.pop('_a', None)
            r = len(fa['pt'].split()) / max(1, len(fa['en'].split()))
            if not 0.7 <= r <= 1.5:
                print('RATIO', b['n'], k, j, round(r, 2))

# correções pontuais (lettering completa o áudio)
def patch(n, en_old, en_new, pt_old, pt_new):
    for m in blocos[n - 1]['mini']:
        for fa in m['falas']:
            if en_old in fa['en']:
                assert pt_old in fa['pt'], (n, pt_old)
                fa['en'] = fa['en'].replace(en_old, en_new)
                fa['pt'] = fa['pt'].replace(pt_old, pt_new)
                return
    raise SystemExit(f'patch não aplicado: {en_old}')
patch(4, 'She had already come like 3...', 'She had already come like 3 times, and I kept fucking that hot ass of hers.',
      'Ela já tinha gozado tipo 3...', 'Ela já tinha gozado tipo 3 vezes, e eu continuei comendo aquele rabo gostoso dela.')
patch(5, "Here it's", 'Hear it straight from her…', 'Aqui está…', 'Ouça direto dela…')

def tosec(t):
    m, s = t.split(':'); return int(m) * 60 + int(s)

fd = f'{D}/frames'
shutil.rmtree(fd, ignore_errors=True); os.makedirs(fd)
n_img = n_txt = 0
for b in blocos:
    mid = b.pop('_id')
    minis = b['mini']
    def mini_of(sec):
        for m in minis:
            if tosec(m['inicio']) <= sec <= tosec(m['fim']):
                return m
        return minis[-1]
    for sec, slug, leg, crop in PICKS[mid]:
        im = Image.open(f'{W}/VSL-Pipeline-MICRO-{mid}/full/{sec:05d}.jpg').convert('RGB')
        if crop:
            w, h = im.size
            im = im.crop((0, int(crop[0] * h), w, int(crop[1] * h)))
        fn = f"b{b['n']:02d}_{slug}_00-{sec // 60:02d}-{sec % 60:02d}.jpg"
        im.save(f'{fd}/{fn}', quality=88)
        mini_of(sec)['prints'].append({'ts': f'{sec // 60}:{sec % 60:02d}', 'legenda': leg, 'arquivo': fn})
        n_img += 1
    for sec, ts, desc in CENAS.get(mid, []):
        mini_of(sec).setdefault('cenas_texto', []).append({'ts': ts, 'descricao': desc})
        n_txt += 1

FOLDER = 'https://drive.google.com/drive/folders/1t7Wh9_k_YUoNFRi1wHC8tfnu8AffIpiD'
fontes = '; '.join(f"MICRO {b['titulo'].split(' — ')[0][6:]} '{b['titulo'].split(chr(39))[1]}' ({b['fim']})" for b in blocos)
doc = dict(
    titulo='MICROLEADS — 10 MICROS (SodaHoney, Vigor Boost, RedHorse, JellyRock A e B, Honeyfil A e B, Honey Peak, SodaPeak) — Transcrição EN + Tradução PT-BR + Prints',
    fonte=f'Fonte: 10 vídeos da pasta do Drive ({FOLDER}), extraídos inteiros, na ordem da pasta: {fontes}. '
          'A JellyRock VSL B veio em 2 arquivos (parte a e parte b), mantidos como 2 blocos. '
          'Transcrição: AssemblyAI (speaker labels), falantes conferidos pelos frames. Tradução fiel: nomes, marcas, dólares, '
          'polegadas e referências dos EUA mantidos; registro vulgar preservado.',
    nota_prints='Cada BLOCO é uma micro, com o próprio relógio (0:00 → fim do vídeo). Prints: frames de 1 em 1 s escolhidos nos momentos-chave '
                '(narrador, letterings, provas, produto, animações, deepfakes de famosos sem conteúdo sexual), nomeados bNN_descricao_HH-MM-SS.jpg '
                '(bNN = número do bloco). Narradores que aparecem de topless (cowgirl da micro 10, "médica" da 11b, loira de boné da 14, '
                'mulheres da sauna na 18) entram recortados no rosto ou na metade de baixo do quadro (produto/b-roll), com o lettering na legenda. '
                'Cenas pornô/de nudez explícita NÃO entram como imagem: ficam listadas em texto em cada mini-bloco ("Cenas explícitas neste trecho"), '
                'com o tempo exato, a descrição e o lettering, para o editor localizar no vídeo original. A micro 13 é inteira imagem de IA com nudez/sexo, '
                'por isso tem só 2 prints recortados (a tigela de mel).',
    correcoes_asr=" | ".join([
        "Nomes que o ASR quebrou em 2 frases juntados: 'Dr. Peter Attia' (micros 10, 11b, 18) e 'Dr. Annika Ackerman' (15; o lettering escreve 'ANIKA').",
        "MICRO 10, 1:02–1:06: o áudio do Joe Rogan corta em 'like 3'; completado pelo lettering: 'she had already come like 3 times', 'and I kept fucking that hot ass of hers'. A troca para o Stallone ('This was the same trick...') foi separada pelo tempo das palavras.",
        "MICRO 10, 2:30: 'horse gelatine' → 'horse gelatin'.",
        "MICRO 11a, 1:50: o ASR ouviu 'Here it's' (o vídeo corta no meio da frase); o lettering mostra 'hear it straight from her', que abre a parte b.",
        "MICRO 11a, 0:54: o lettering fala em '340% increase', mas o gráfico na tela mostra '+251%' (inconsistência do original, mantida).",
        "MICRO 11b, 2:02: 'make Make her come' → 'make her come'.",
        "MICRO 15, 0:28: 'activates It activates' → 'activates'.",
        "MICRO 08: 'the Johnson' (gíria para pênis) e 'jack' (o lettering confirma 'THEIR JACK') mantidos como no original.",
        "MICRO 14 termina cortado no clipe do Joe Rogan: 'The guy'. O lettering desse clipe diz 'THEY TRIED TO KILL HIM FOR SAVING MEN'S ERECTIONS'.",
        "MICROS 15 e 18: os gemidos ('Ooooooh', 'Oh, oh, oh') são o áudio da cena, marcados como GEMIDOS.",
    ]),
    falantes=falantes,
    frames_dir=fd,
    img_width_in=2.35,
    cenas_texto_titulo='Cenas explícitas neste trecho (sem imagem — localizar no vídeo original):',
    blocos=blocos,
)
json.dump(doc, open(f'{D}/doc.json', 'w'), ensure_ascii=False, indent=1)
print('ok', n_img, 'prints;', n_txt, 'cenas em texto;', len(falantes), 'falantes')
