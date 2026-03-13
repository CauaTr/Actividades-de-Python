#Pegue o preço, a quatidade de maços e o tempo em anos que ela fuma, quanto ela já gastour fumando?

#Coleta os valores necessários para o calculo
maco = int(input('Quantos maços de cigarro você fuma por dia?: ')) #Maços por dia
preco = float(input('Qual é o preço do maço de cigarro?: ')) #Preço do maço
ano = int(input('A quanto tempo (em anos) você fuma?: ')) #A quantos anos fuma

#Transforma o valor de anos pra dias
dias = ano*365

#faz o calculo de quanto gasta com cigarro por dia
mapd = maco*preco

#faz o calculo de quanto ele gasta por ano
piano = mapd*dias

#Retorna o quanto o usuário já gastou com cigarro
print(f'Você gasta aproximadamente R${mapd:.2f} com cigarro por dia, o que significa que, em {ano} ano(s), você já gastou, aproximadamente R${piano:.2f} com cigarros')