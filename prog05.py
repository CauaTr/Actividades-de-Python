#Kilometragem por litro de um carro

#Recebe os valores do calculo
kilo = float(input('Quantos Kilometros a ser percorrida pelo carro?: '))#Kilometragem
litro = float(input('Quantos litros de combustível o carro tem?: '))#Litro de combustível

#Calcula a Kilometragem por litro
kml = kilo/litro

#Retorna a Kilometragem por litro
print(f"A kilometragem por litro desse carro é de {kml:.2f}Km/L")