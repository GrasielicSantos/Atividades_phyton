# Entrada do número
n = int(input("Digite um número inteiro: "))

# Inicializa o fatorial como 1
fatorial = 1

# Calcula o fatorial usando um laço for
for i in range(1, n + 1):
    fatorial = fatorial * i
    print(fatorial)

# Exibe o resultado
print(f"O fatorial de {n} é {fatorial}")
