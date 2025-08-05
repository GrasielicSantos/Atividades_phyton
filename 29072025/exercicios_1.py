nome_do_arquivo ="29072025\\nome.txt"
# Solicita 3 nomes do usuário
nomes = []
for i in range(3):
    nome = input(f"Digite o {i + 1}º nome: ")
    nomes.append(nome)

# Grava os nomes no arquivo nomes.txt, cada um em uma nova linha
with open("29072025\\nomes.txt", "w",) as arquivo:
    for nome in nomes:
        arquivo.write(nome + "\n")

print("Nomes gravados com sucesso no arquivo nomes.txt!")