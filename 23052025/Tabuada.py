# Cabeçalho das tabuadas
for i in range(1, 11):
    print(f"Tabuada do {i}".center(15), end=" ")
print()

# Linhas com os cálculos de 1 a 10
for j in range(1, 11):  # Linha de multiplicadores
    for i in range(1, 11):  # Colunas das tabuadas
        print(f"{i} x {j} = {i*j}".center(15), end=" ")
    print()
