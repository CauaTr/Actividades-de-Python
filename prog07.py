#A caixa tem notas de 50, 20 e 10, considerando uma quantia múltipla de 10, faça um algoritmo que calcule quantas notas para compor o valor (130 (50=2) (20=1) (10=1))

#Requisita o valor em dinheiro pro usuário
dinheiro = float(input('Digite o valor em dinheiro: R$'))

#Calcula a quantidade de notas e vai reduzindo o numero
#Numero que será reduzindo
din_red = dinheiro

#Redutor
redutor = 0

#Notas de 50
cinquenta = din_red//50
redutor = cinquenta*50
din_red = din_red-redutor

#Notas de 20
vinte = din_red//20
redutor = vinte*20
din_red = din_red-redutor

#Notas de 10
dez = din_red//10
redutor = dez*10
din_red = din_red-redutor

#Retorna a quantidade de notas e o valor digitado para o usuário
print(f'Valor digitado R${dinheiro}: |50 = {cinquenta}|20 = {vinte}|10 = {dez}|')