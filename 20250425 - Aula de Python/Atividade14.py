nome = input("Digite o nome do aluno: ")
nota = float(input("Digite a nota do aluno (0 a 10): "))

# Classificação da nota
if nota >= 9:
    classificacao = "Excelente"
elif nota >= 7:
    classificacao = "Bom"
elif nota >= 5:
    classificacao = "Satisfatório"
elif nota >= 3:
    classificacao = "Ruim"
else:
    classificacao = "Péssimo"

# Exibe o resultado
print(f"O aluno {nome} obteve nota {nota} e foi classificado como: {classificacao}")

