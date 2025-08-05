# Lista para armazenar as palavras
palavras = []

print("Digite palavras uma por vez. Digite '0' para encerrar.")

# Entrada das palavras
while True:
    palavra = input("Digite uma palavra: ")
    if palavra == "0":
        break
    palavras.append(palavra)

# Verifica se há palavras na lista
if palavras:
    # Solicita a palavra que o usuário deseja contar
    palavra = input("Digite a palavra que deseja contar: ")
    
    # Conta as ocorrências
    quantidade = palavras.count(palavra)
    
    # Exibe o resultado
    print(f"A palavra '{palavra}' apareceu {quantidade} vez(es) na lista.")
else:
    print("Nenhuma palavra foi informada.")