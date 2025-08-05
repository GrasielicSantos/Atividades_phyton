def classificar_medias(lista_medias):
    situacoes = {
        "Aprovado": 0,
        "Recuperação": 0,
        "Reprovado": 0
    }
    
    for media in lista_medias:
        if media >= 7:
            situacoes["Aprovado"] += 1
        elif media >= 5:
            situacoes["Recuperação"] += 1
        else:
            situacoes["Reprovado"] += 1
    
    return situacoes

# Lista para armazenar as médias
medias = []

print("Digite a média dos alunos. Para encerrar, digite 0.")

while True:
    entrada = input("Digite a média do aluno: ")

    if entrada == "0":
        break

    # Aceita apenas números válidos entre 0 e 10
    ponto = 0
    numero_valido = True
    for caractere in entrada:
        if caractere == '.':
            ponto += 1
            if ponto > 1:
                numero_valido = False
                break
       

    if numero_valido:
        media = float(entrada)
        if 0 <= media <= 10:
            medias.append(media)
        else:
            print("Digite uma média entre 0 e 10.")
    else:
        print("Entrada inválida. Digite apenas números (ex: 7 ou 7.5).")

# Chama a função e exibe o resultado
resultado = classificar_medias(medias)
print ("=="*50)
print("--- Classificação das Médias ---")
print(f"Aprovado(s): {resultado['Aprovado']}")
print(f"Recuperação: {resultado['Recuperação']}")
print(f"Reprovado(s): {resultado['Reprovado']}")
print ("=="*50)





