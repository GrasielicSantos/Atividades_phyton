# Listas para armazenar os dados
nomes = []
notas_p1 = []
notas_p2 = []
medias = []
situacoes = []

# Entrada dos dados dos 10 alunos
for i in range(10):
    print(f"\nAluno {i + 1}")
    nome = input("Nome: ")
    p1 = float(input("Nota P1: "))
    p2 = float(input("Nota P2: "))

    nomes.append(nome)
    notas_p1.append(p1)
    notas_p2.append(p2)

# Cálculo das médias e situações
for i in range(10):
    media = (notas_p1[i] + notas_p2[i]) / 2
    medias.append(media)
    if media >= 7.0:
        situacoes.append("Aprovado")
    else:
        situacoes.append("Reprovado")

# Cálculo das médias da turma
soma_p1 = 0
soma_p2 = 0
for i in range(10):
    soma_p1 += notas_p1[i]
    soma_p2 += notas_p2[i]

media_turma_p1 = soma_p1 / 10
media_turma_p2 = soma_p2 / 10

# Impressão dos dados em formato de tabela
print("\n{:<15} {:>6} {:>6} {:>6} {:>10}".format("Nome", "P1", "P2", "Média", "Situação"))
print("-" * 50)
for i in range(10):
    print("{:<15} {:>6.1f} {:>6.1f} {:>6.1f} {:>10}".format(nomes[i], notas_p1[i], notas_p2[i], medias[i], situacoes[i]))

# Impressão das médias da turma
print("\nMédia da turma na P1: {:.2f}".format(media_turma_p1))
print("Média da turma na P2: {:.2f}".format(media_turma_p2))