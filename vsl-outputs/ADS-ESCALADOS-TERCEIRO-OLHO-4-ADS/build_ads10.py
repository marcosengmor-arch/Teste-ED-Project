import json, re, shutil
A=json.load(open('VSL-Pipeline-ADS8/doc.json')); B=json.load(open('VSL-Pipeline-ADS9/doc.json'))
src=[('VSL-Pipeline-ADS8',b) for b in A['blocos']]+[('VSL-Pipeline-ADS9',b) for b in B['blocos']]
blocos=[]; fal=[]
for n,(W,b) in enumerate(src,1):
    b=json.loads(json.dumps(b)); old=b['n']; b['n']=n
    b['titulo']=re.sub(r'^AD \d\d',f'AD {n:02d}',b['titulo'])
    for p in b['prints']:
        new=re.sub(r'^ad\d\d_',f'ad{n:02d}_',p['arquivo'])
        shutil.copy(f'{W}/frames/{p["arquivo"]}',f'VSL-Pipeline-ADS10/frames/{new}'); p['arquivo']=new
    for f in b['falas']:
        if f['falante'] not in fal: fal.append(f['falante'])
    blocos.append(b)
doc={"titulo":"ADS ESCALADOS — Terceiro olho (4 anúncios) — Transcrição EN + Tradução PT-BR + Prints",
 "fonte":"Fonte: 4 vídeos do Drive, verticais 9:16, cerca de 2:03 cada: AD 01 'AD ESCALADO 05', AD 02 'AD ESCALADO NOVO 03', AD 03 'AD ESCALADO NOVO 02', AD 04 'AD ESCALADO NOVO'. Transcrição: AssemblyAI (speaker labels), falantes conferidos pelos frames. Tradução fiel: nomes, valores e referências mantidos como falados. "
  "ADs 01, 02 e 03 têm o MESMO corpo a partir de ~0:08 (podcast com apresentador de camisa polo preta e entrevistador de cabelo cacheado: manuscritos de 3.000 anos, a pineal como terceiro olho, a estátua de 4 metros do Vaticano, 1% controla bancos e mídia, o truque com os dedos vazado dos Arquivos Secretos em 2019, 77.000 pessoas, $97 grátis por 2 horas, removido 5 vezes) e só trocam o gancho: AD 01 'o Vaticano está silenciando quem mostra o ritual do Rei Salomão' (tela dividida com homem de óculos reagindo); AD 02 'este truque bíblico vazou dos Arquivos Secretos do Vaticano… em até 2 minutos' (rabino fazendo triângulo com os dedos e olho cósmico); AD 03 'todos precisam descalcificar a pineal' (lettering 'JOE DISPENZA REVEALED THE FASTEST WAY TO OPEN THE THIRD EYE.'). "
  "AD 04 tem roteiro próprio, formato 'clipe banido': um âncora apresenta o vídeo em que 'o Gates' invade a entrevista de um neurocientista (avatar, camiseta cinza; aparenta ser o mesmo rosto do Joe Dispenza do AD 03), que conta o ritual de 15 segundos dos manuscritos judaicos, os Rockefeller e Rothschild, o rabino em Israel, 77.000 pessoas, 900.000 alcançados e derrubado 5 vezes.",
 "nota_prints":"Minutagens: cada trecho traz o [m:ss] em que começa. Prints: frames dos momentos em que muda a cena, o lettering ou aparece o B-roll, com legenda descrevendo a imagem e o texto queimado no vídeo, nomeados adNN_descricao_HH-MM-SS.jpg na pasta frames/. Correções de ASR: AD 01, 'ancient civilizations called The Vatican has hidden' completado com 'the third eye' (legenda em 0:32) e tropeço de edição em 1:35 normalizado ('donated part of the unexpected amounts of money'); AD 04, removidos os 'um/uh' de 1:05; 'he and powerful people in a circle' mantido como falado.",
 "falantes":fal,"blocos":blocos}
json.dump(doc,open('VSL-Pipeline-ADS10/doc.json','w'),ensure_ascii=False,indent=1)
print(len(blocos),'ads',sum(len(b['falas']) for b in blocos),'trechos',sum(len(b['prints']) for b in blocos),'prints')
for b in blocos: print(b['n'],b['titulo'][:90],len(b['prints']))
