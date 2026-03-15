#Fazer um algoritmo que exiba o próximo múltiplo de 5 com base em qualquer numero inteiro digitado

#Pede um número pro usuário
num = int(input('Digite um número: '))

#Calcula o resto do número dividido por 5
resto = num % 5

#Verifica quanto falta para o próximo múltiplo de 5
prox = 5-resto

#Retorna pro usuário o próximo múltiplo de 5
print(f'Partindo do número {num}, o próximo número múltiplo de 5 é {num+prox}')