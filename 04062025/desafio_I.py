# Inicializa a lista principal
numeros = []

# Entrada de dados do usuário
while True:
    num = int(input("Digite um número (0 para encerrar): "))
    if num == 0:
        break
    numeros.append(num)

# Criação das listas de pares e ímpares
pares = []
impares = []

for n in numeros:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)

# Ordenação das listas
numeros.sort()
pares.sort()
impares.sort()

# Impressão das listas ordenadas
print(f"Lista completa:{numeros}")
print(f"Números pares:{pares}")
print(f"Números ímpares:{impares}")

# Soma manual dos valores da lista original
soma = 0
for n in numeros:
    soma += n

print(f"Soma dos números digitados:{soma}")
