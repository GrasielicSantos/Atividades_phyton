def contar_vogais(frase):
    vogais = "aeiou"
    contador = 0
    for letra in frase.lower():  # Converte tudo para minúsculo
        if letra in vogais:
            contador += 1
    return contador

# Solicita uma frase ao usuário
frase_usuario = input("Digite uma frase: ")

# Chama a função e armazena o resultado
quantidade_vogais = contar_vogais(frase_usuario)

# Exibe o resultado
print("=="*50)
print(f"A frase contém {quantidade_vogais} vogais.")
print("=="*50)