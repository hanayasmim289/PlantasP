import pandas as pd
import json
import time
import re
import unicodedata

BAN='https://www.atermaisdigital.cnptia.embrapa.br/web/banana/doencas'
CUP='https://www.infoteca.cnptia.embrapa.br/bitstream/doc/1001051/1/DoencasdoCupuacuzeiro.pdf'
MAN='https://www.embrapa.br/web/mandioca-e-fruticultura/vassoura-de-bruxa-da-mandioca'
CAC='https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/1149337/1/27394.pdf'
GUA='https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/678661/1/S37381.pdf'
rows=[
('B1','banana','sigatoka-negra','Pseudocercospora fijiensis','fungo',['estrias marrons','face inferior','necrose','bordas irregulares'],BAN),
('B2','banana','sigatoka-amarela','Mycosphaerella musicola','fungo',['estrias amarelas','face superior','lesões elípticas','bordas regulares'],BAN),
('B3','banana','moko','Ralstonia solanacearum','bactéria',['folhas jovens amarelas','folhas quebradas','podridão seca','fruto pardo'],BAN),
('B4','banana','podridão-mole','Erwinia carotovora (nome da fonte)','bactéria',['rizoma podre','odor fétido','murcha','pseudocaule podre'],BAN),
('C1','cupuaçu','vassoura-de-bruxa','Moniliophthora perniciosa','fungo',['brotos laterais','ramos engrossados','flores secas','frutos escuros'],CUP),
('M1','mandioca','vassoura-de-bruxa','Rhizoctonia theobromae','fungo',['brotos finos','morte descendente','internódios curtos','necrose vascular'],MAN),
('A1','cacau','vassoura-de-bruxa','Moniliophthora perniciosa','fungo',[],CAC),
('A2','cacau','podridão-parda','Phytophthora spp.','oomiceto',[],CAC),
('G1','guaraná','antracnose','não especificado neste resumo','não verificado',[],GUA),
('G2','guaraná','superbrotamento','não especificado neste resumo','não verificado',[],GUA)]
fichas=[dict(zip(['id','cultura','doenca','agente','tipo','sintomas','fonte'],r)) for r in rows]



def norm(texto):
    texto = unicodedata.normalize('NFD', texto.lower())
    letras = []
    for letra in texto:
        if unicodedata.category(letra) != 'Mn':
            letras.append(letra)
    return ''.join(letras)


def buscar(cultura, texto):
    candidatos = []
    for ficha in fichas:
        if norm(ficha['cultura']) != norm(cultura):
            continue
        pontos = 0
        for sintoma in ficha['sintomas']:
            if norm(sintoma) in norm(texto):
                pontos += 1
        candidatos.append((pontos, ficha))
    candidatos.sort(key=lambda item: item[0], reverse=True)
    return candidatos




casos = [
    ('Bananeira com riscos castanhos por baixo das folhas e tecido morto', 'B1', 'banana'),
    ('Na banana aparecem riscos escuros na parte de baixo da folha', 'B1', 'banana'),
    ('Folhas da bananeira com manchas de contorno desigual e partes mortas', 'B1', 'banana'),
    ('Banana com estrias marrons e manchas irregulares', 'B1', 'banana'),
    ('Bananeira com riscos amarelados na parte de cima da folha', 'B2', 'banana'),
    ('Banana com manchas ovais de contorno bem definido', 'B2', 'banana'),
    ('Folhas da banana com linhas amarelas e lesões alongadas', 'B2', 'banana'),
    ('Banana com estrias amarelas na face superior', 'B2', 'banana'),
    ('As folhas novas da banana amarelaram e o fruto ficou marrom', 'B3', 'banana'),
    ('Bananeira com folhas partidas e apodrecimento seco', 'B3', 'banana'),
    ('Fruto da banana escurecido e folhas novas amarelas', 'B3', 'banana'),
    ('Banana com podridão seca e fruto pardo', 'B3', 'banana'),
    ('Bananeira murcha com cheiro ruim e base apodrecida', 'B4', 'banana'),
    ('O rizoma da banana está apodrecendo e tem mau cheiro', 'B4', 'banana'),
    ('Banana com pseudocaule apodrecido e folhas murchas', 'B4', 'banana'),
    ('Banana com rizoma podre e odor fétido', 'B4', 'banana'),
    ('Cupuaçuzeiro com muitos brotos nos lados dos galhos e ramos grossos', 'C1', 'cupuaçu'),
    ('Cupuaçu com flores ressecadas e frutos escurecidos', 'C1', 'cupuaçu'),
    ('Galhos do cupuaçu ficaram grossos e nasceram brotações laterais', 'C1', 'cupuaçu'),
    ('Cupuaçu com ramos engrossados e flores secas', 'C1', 'cupuaçu'),
    ('Mandioca com brotações delgadas e pouca distância entre os nós', 'M1', 'mandioca'),
    ('Ramos da mandioca morrendo da ponta para baixo', 'M1', 'mandioca'),
    ('Mandioca com tecido vascular necrosado e brotos estreitos', 'M1', 'mandioca'),
    ('Mandioca com brotos finos e internódios curtos', 'M1', 'mandioca'),
    ('Minha planta está feia', None, ''),
    ('Banana murcha depois de dias sem rega', None, 'banana'),
    ('Mandioca sem água há dias', None, 'mandioca'),
    ('Cupuaçu sem sintomas descritos', None, 'cupuaçu')
]


def avaliar(lista, esperado):
    if esperado is None:
        return not lista, not lista
    return lista[:1] == [esperado], esperado in lista




ALIASES = {'banana':['banana','bananeira'], 'cupuaçu':['cupuaçu','cupuaçuzeiro'], 'mandioca':['mandioca','macaxeira','aipim'], 'cacau':['cacau','cacaueiro'], 'guaraná':['guaraná','guaranazeiro']}
SIN = {
'estrias marrons':['riscos castanhos','riscos escuros'], 'face inferior':['por baixo das folhas','parte de baixo da folha'], 'necrose':['tecido morto','partes mortas'], 'bordas irregulares':['contorno desigual','manchas irregulares'],
'estrias amarelas':['riscos amarelados','linhas amarelas'], 'face superior':['parte de cima da folha'], 'lesões elípticas':['manchas ovais','lesões alongadas'], 'bordas regulares':['contorno bem definido'],
'folhas jovens amarelas':['folhas novas amarelas','folhas novas da banana amarelaram'], 'folhas quebradas':['folhas partidas'], 'podridão seca':['apodrecimento seco'], 'fruto pardo':['fruto ficou marrom','fruto da banana escurecido'],
'rizoma podre':['rizoma da banana está apodrecendo','base apodrecida'], 'odor fétido':['cheiro ruim','mau cheiro'], 'murcha':['murchas'], 'pseudocaule podre':['pseudocaule apodrecido'],
'brotos laterais':['brotos nos lados','brotações laterais'], 'ramos engrossados':['ramos grossos','galhos do cupuaçu ficaram grossos'], 'flores secas':['flores ressecadas'], 'frutos escuros':['frutos escurecidos'],
'brotos finos':['brotações delgadas','brotos estreitos'], 'internódios curtos':['pouca distância entre os nós'], 'morte descendente':['morrendo da ponta para baixo'], 'necrose vascular':['tecido vascular necrosado']}
def contem(texto, termo):
    return bool(re.search(r'\b'+re.escape(norm(termo))+r'\b', norm(texto)))
def cultura_de(texto):
    achadas=[c for c, termos in ALIASES.items() if any(contem(texto,t) for t in termos)]
    return achadas[0] if len(achadas)==1 else ''
def local(texto, dados=None, sinonimos=True):
    inicio=time.perf_counter()
    dados=dados or {}
    cultura=cultura_de(texto) or cultura_de(str(dados.get('cultura','')))
    consulta=texto+' '+' '.join(map(str,dados.get('sintomas') or []))
    agua=any(contem(texto,t) for t in ['sem água','sem rega','falta de água']) or dados.get('falta_agua') is True
    candidatos=[]
    for f in fichas:
        if f['cultura']!=cultura or not f['sintomas']: continue
        ac=[s for s in f['sintomas'] if any(contem(consulta,t) for t in [s]+(SIN.get(s,[]) if sinonimos else []))]
        if ac and not agua:
            faltam=[s for s in f['sintomas'] if s not in ac]
            candidatos.append(dict(f,pontos=len(ac),concordancias=ac,nao_informados=faltam,confianca='média' if len(ac)>=2 else 'baixa'))
    candidatos.sort(key=lambda f:-f['pontos'])
    for i,f in enumerate(candidatos):
        outro=candidatos[1 if i==0 else 0] if len(candidatos)>1 else None
        diferencas=[s for s in f['nao_informados'] if not outro or s not in outro['sintomas']]
        f['proxima_observacao']=next(iter(diferencas),'Verificar outros sinais e evolução.')
    aviso='Hipóteses; confirme com agrônomo ou laboratório.'
    if agua: aviso='Possível estresse hídrico; verificar umidade do solo. '+aviso
    elif not candidatos: aviso='Informe cultura, órgão e sintomas. '+aviso
    return dict(hipoteses=candidatos[:5],orientacao=aviso,trace=[{'extracao':dados,'cultura_normalizada':cultura},{'consulta_local':[f['id'] for f in fichas if f['cultura']==cultura]}],segundos=time.perf_counter()-inicio)


# Ampliação da base, a partir de publicações consultadas.
CAC1='https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/375788/1/CACAU.pdf#page=22'
CAC2='https://repositorio-dspace.agricultura.gov.br/bitstream/1/432/1/boletim-tecnico-no-221-2021_compressed.pdf#page=125'
GUA2='https://www.infoteca.cnptia.embrapa.br/bitstream/doc/666040/1/sistemadeproducaodegurana.pdf#page=24'
novas={
'A1':('Moniliophthora perniciosa','fungo',['gemas inchadas','ramos secos','fruto duro','crescimento rápido das gemas'],CAC1),
'A2':('Phytophthora spp.','oomiceto',['mancha parda no fruto','lesão cresce rapidamente','podridão mole','odor de peixe'],CAC2),
'G1':('Colletotrichum guaranicola','fungo',['manchas marrom-avermelhadas','margens enrugadas','folhas novas secas','lesões nas bordas'],GUA2),
'G2':('Fusarium decemcellulare','fungo',['brotações sucessivas','brotos muito próximos','massa densa de brotos'],GUA2)}
for f in fichas:
    if f['id'] in novas:
        f.update(zip(['agente','tipo','sintomas','fonte'],novas[f['id']]))
# Sinônimos documentados nas fontes; não é uma consulta taxonômica online.
nomes={'Mycosphaerella fijiensis':'Pseudocercospora fijiensis','Ceratobasidium theobromae':'Rhizoctonia theobromae','Oncobasidium theobromae':'Rhizoctonia theobromae','Marasmius perniciosus':'Moniliophthora perniciosa'}
def resolver_nome(nome):
    return next((v for k,v in nomes.items() if norm(k)==norm(nome)),nome)
# Casos adicionais escritos a partir das fichas, não são observações de campo.
casos_novos=[
('Cacaueiro com gemas inchadas e ramos secos','A1','cacau'),
('Cacau com fruto duro e galhos ressecados','A1','cacau'),
('No cacau as gemas crescem depressa e depois secam','A1','cacau'),
('Cacaueiro com vassouras de ramos secos','A1','cacau'),
('Cacau com mancha parda no fruto e odor de peixe','A2','cacau'),
('Cacaueiro com podridão mole no fruto','A2','cacau'),
('Cacau com lesão que se espalha depressa pelo fruto','A2','cacau'),
('Cacau com manchas castanhas e cheiro de peixe','A2','cacau'),
('Guaraná com manchas marrom-avermelhadas nas folhas','G1','guaraná'),
('Guaranazeiro com margens enrugadas e folhas novas secas','G1','guaraná'),
('Guaraná com manchas escuras nas bordas das folhas','G1','guaraná'),
('Guaranazeiro com folhas jovens completamente ressecadas','G1','guaraná'),
('Guaraná com brotações sucessivas nos ramos','G2','guaraná'),
('Guaranazeiro com brotos muito próximos','G2','guaraná'),
('Guaraná com um aglomerado compacto de brotações','G2','guaraná'),
('Guaranazeiro com muitos brotos agrupados no caule','G2','guaraná'),
('Cacau sem água há dias',None,'cacau'),
('Guaraná sem rega e murcho',None,'guaraná'),
('Banana e mandioca com manchas',None,''),
('Cacau sem descrição dos sintomas',None,'cacau'),
('Guaraná com folhas normais',None,'guaraná'),
('Cupuaçu com possível deficiência nutricional',None,'cupuaçu')]
casos=casos+casos_novos
# As regras anteriores são mantidas sem ajuste aos novos enunciados.
def diagnosticar(texto,dados=None,sinonimos=True,limite_atributos=None):
    dados=dict(dados or {})
    if limite_atributos is not None:
        dados['sintomas']=(dados.get('sintomas') or [])[:limite_atributos]
    r=local(texto,dados,sinonimos)
    for f in r['hipoteses']:
        f['agente']=resolver_nome(f['agente'])
        f['discordancias']=[s for s in f['sintomas'] if contem(texto,'sem '+s)]
        f['pontos']-=len(f['discordancias'])
        f['confianca']='baixa' if f['discordancias'] else f['confianca']
    r['hipoteses']=[f for f in r['hipoteses'] if f['pontos']>0]
    r['hipoteses'].sort(key=lambda f:-f['pontos'])
    if any(f['id']=='M1' for f in r['hipoteses']):
        r['orientacao']+=' Suspeita de praga quarentenária: avise a Defesa Agropecuária estadual e não movimente material vegetal.'
    if contem(texto,'deficiência nutricional'):
        r['orientacao']+=' Investigar possível causa nutricional com profissional.'
    return r

def avaliar_local():
    resultados=[]
    for i,(texto,esperado,cultura) in enumerate(casos):
        linha={'texto':texto,'esperado':esperado,'grupo':'original' if i<28 else 'ampliado'}
        for metodo,flag in [('literal',False),('sinonimos',True)]:
            r=diagnosticar(texto,sinonimos=flag); ids=[f['id'] for f in r['hipoteses']]
            a,b=avaliar(ids,esperado)
            tipo=next((f['tipo'] for f in fichas if f['id']==esperado),None)
            linha[metodo]=dict(resposta=r,top1=a,top5=b,tipo_correto=(r['hipoteses'][0]['tipo']==tipo if r['hipoteses'] else False) if esperado else None)
        resultados.append(linha)
    return resultados

def resumo(resultados):
    for grupo in ['todos','original','ampliado']:
        for m in ['literal','sinonimos']:
            rs=[r for r in resultados if grupo=='todos' or r['grupo']==grupo]; pos=[r for r in rs if r['esperado']]; neg=[r for r in rs if not r['esperado']]
            print(grupo,m,'positivos',len(pos),'top1',sum(r[m]['top1'] for r in pos),'top5',sum(r[m]['top5'] for r in pos),'tipo',sum(r[m]['tipo_correto'] for r in pos),'negativos',sum(r[m]['top1'] for r in neg),'/',len(neg))

def consultar_ncbi(nome):
    """Busca o nome do agente na base de taxonomia do NCBI."""
    from urllib.parse import urlencode
    from urllib.request import urlopen
    endereco = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    parametros = urlencode({"db": "taxonomy", "term": nome, "retmode": "json", "retmax": 5})
    try:
        with urlopen(endereco + "?" + parametros, timeout=10) as resposta:
            dados = json.load(resposta)
        ids = dados["esearchresult"]["idlist"]
        return {"nome": nome, "ids": ids, "links": ["https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=" + i for i in ids]}
    except Exception as erro:
        return {"nome": nome, "erro": str(erro)}

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(); parser.add_argument('--texto'); parser.add_argument('--avaliar',action='store_true'); parser.add_argument('--taxonomia'); args=parser.parse_args()
    if args.taxonomia: print(json.dumps(consultar_ncbi(args.taxonomia),ensure_ascii=False,indent=2))
    elif args.avaliar:
        rs=avaliar_local(); resumo(rs); print(json.dumps(rs,ensure_ascii=False))
    elif args.texto: print(json.dumps(diagnosticar(args.texto),ensure_ascii=False,indent=2))
    else: parser.error('Informe --texto ou --avaliar')
