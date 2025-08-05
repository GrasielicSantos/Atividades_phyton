# Listas para armazenar os dados
nomes = []
notas_p1 = []
notas_p2 = []
medias = []
situacoes = []

# Leitura dos dados dos 10 alunos
for i in range(10):
    print(f"\nAluno {i+1}")
    nome = input("Nome: ")
    p1 = float(input("Nota P1: "))
    p2 = float(input("Nota P2: "))

    media = (p1 + p2) / 2
    situacao = "Aprovado" if media >= 7.0 else "Reprovado"

    nomes.append(nome)
    notas_p1.append(p1)
    notas_p2.append(p2)
    medias.append(media)
    situacoes.append(situacao)
# Cálculo das médias da turma (sem usar sum)
soma_p1 = 0
soma_p2 = 0

for i in range(10):
    soma_p1 += notas_p1[i]
    soma_p2 += notas_p2[i]

media_p1 = soma_p1 / 10
media_p2 = soma_p2 / 10

# Impressão da tabela
print("\n{:<15} {:>6} {:>6} {:>6} {:>10}".format("Nome", "P1", "P2", "Média", "Situação"))
print("-" * 50)
for i in range(10):
    print("{:<15} {:>6.1f} {:>6.1f} {:>6.1f} {:>10}".format(
        nomes[i], notas_p1[i], notas_p2[i], medias[i], situacoes[i]))

print(f"\nMédia da Turma Prova 1: {media_p1:.2f}")
print(f"Média da Turma Prova 2: {media_p2:.2f}")