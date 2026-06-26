#Tabuada de multiplicação
numero = int(input("Digite um número para a tabuada: "))

for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")


#solicite numeros pares ao usuario
limite = int(input("Digite um limite para exibir os números pares: "))  

for i in range(2, limite + 1,2):
    print(i)    

#Soma de intervalos
n = int(input("Digite um numero: "))   

soma = 0
for i in range(1, n + 1):
    soma += i

print(f"A soma de 1 ate {n} é: {soma}")

#Calculo de fatorial
n = int(input("Digite um número: "))  
     
fatorial = 1
for i in range(1, n + 1):
    fatorial *= i

print(f"O fatorial de {n} é: {fatorial}")