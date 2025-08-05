texto = input("Digite uma palavra ou frase: ")
invertido = ""

for caractere in texto:
    invertido = caractere + invertido

print("De trás para frente:", invertido)