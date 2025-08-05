cadastro = {}

while True:
    nome = input("Digite o nome (ou 'fim' para encerrar): ").strip()
    if nome.lower() == "fim":
        break

    media = float(input(f"Digite a média de {nome}: "))#Entrada da média e cálculo da situação

    if media >= 7:
        situacao = "Aprovado"
    elif media >= 5:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"
    
    cadastro[nome] = {
        "média": media,
        "situação": situacao
    }

print("Lista de Alunos:")# Impressão formatada dos alunos
print("-" * 30)
for nome, dados in cadastro.items():
    print(f"Nome: {nome} | Média: {dados['média']} | Situação: {dados['situação']}")
    print("-" * 30)


