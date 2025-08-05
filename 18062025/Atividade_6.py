def verifica_par_impar(numero):
    if numero % 2 == 0:
        return "par"
    else:
        return "ímpar"

# Listas para armazenar os números
todos_numeros = []
pares = []
impares = []

# Solicita números ao usuário
while True:
    numero = int(input("Digite um número inteiro (0 para sair): "))
    if numero == 0:
        break
    todos_numeros.append(numero)
    
    # Verifica se é par ou ímpar e adiciona à lista correspondente
    if verifica_par_impar(numero) == "par":
        pares.append(numero)
    else:
        impares.append(numero)

# Exibe os resultados
print("\n------------- RESULTADOS -------------")
print("**"*40)
print("Todos os números (ordem decrescente):", sorted(todos_numeros, reverse=True))
print("Números pares (ordem crescente):", sorted(pares))
print("Números ímpares (ordem crescente):", sorted(impares))
print("**"*40)