# Abre o arquivo nomes.txt para leitura
with open("nomes.txt", "r",) as arquivo:
    linhas = arquivo.readlines()

# Exibe os nomes com o número da linha
for i, nome in enumerate(linhas, start=1):
    print(f"{i}: {nome.strip()}")