# Inicializações
maior = 0
menor = 0
soma = 0
for i in range(10):
    numero = int(input(f"Digite o {i+1}º número inteiro: "))
    soma += numero

    if maior is 0 or numero > maior:
        maior = numero
    if menor is 0 or numero < menor:
        menor = numero
media = soma / 10
print(f" Maior valor: {maior}")
print(f" Menor valor: {menor}")
print(f" Média dos números: {media:.2f}")