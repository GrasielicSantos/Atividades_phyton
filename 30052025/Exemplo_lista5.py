compra = [10.2, 3.35, 16.3, ["tomate", "sabonete", "arroz"]]
print(compra)

# Acessa a lista de produtos dentro da lista "compra"
produtos = compra[3]
print(produtos)

# Corrigido: soma os 3 primeiros valores corretamente
total = compra[0] + compra[1] + compra[2]
print(total)

# Lista de letras e números
letra = ["a", "b", "c"]
num = [2, 25, 6]

# Lista contendo duas listas
tudo = [letra, num]
print(tudo)

# Acessando as listas dentro da lista principal
print(f"Letras: {tudo[0]}")
print(f"Números: {tudo[1]}")