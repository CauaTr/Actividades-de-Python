#Média de 4 números

#Solicita 4 número pro usuário
num1 = float(input('Digite o primeiro número: '))
num2 = float(input('Digite o segundo número: '))
num3 = float(input('Digite o terceiro número: '))
num4 = float(input('Digite o quarto número: '))

#Calcúla a média entre os números
media = (num1+num2+num3+num4)/4

#Retorna a média entre os números
print(f'A média entre os números digitados é {media:.2f}')