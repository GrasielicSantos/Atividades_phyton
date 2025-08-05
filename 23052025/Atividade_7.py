print("Números entre 5 e 100 divisíveis por 7 e não múltiplos de 5:")

primeiro = True  # Controle para evitar vírgula no início

for i in range(5, 100):
    if i % 7 == 0 and i % 5 != 0:
        if not primeiro:
            print(", ", end="")
        print(i, end="")
        primeiro = False  # Depois do primeiro número, vírgulas serão usadas
