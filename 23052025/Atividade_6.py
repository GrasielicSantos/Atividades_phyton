# Inicialização
soma_idades_homens = 0
soma_idades_mulheres = 0
soma_total = 0
cont_homens = 0
cont_mulheres = 0

# Leitura dos dados
for i in range(2):
    idade = int(input(f"Digite a idade da pessoa: "))
    sexo = input("Digite o sexo (M/F): ")

    soma_total += idade

    if sexo == "F":
        soma_idades_mulheres += idade
        cont_mulheres += 1
    elif sexo == "M":
        soma_idades_homens += idade
        cont_homens += 1
    else:
        print("Sexo inválido. Ignorando.")

# Cálculo das médias
media_mulheres = soma_idades_mulheres / cont_mulheres if cont_mulheres > 0 else 0
media_homens = soma_idades_homens / cont_homens if cont_homens > 0 else 0
media_geral = soma_total / (cont_homens + cont_mulheres) if (cont_homens + cont_mulheres) > 0 else 0

# Resultados
print("\nResultado:")
print(f"Idade média das mulheres: {media_mulheres:}")
print(f"Idade média dos homens: {media_homens:}")
print(f"Idade média do grupo: {media_geral:}")
