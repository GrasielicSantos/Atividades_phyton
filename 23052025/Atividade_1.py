letra = input("Digite um caractere: ")
letra = letra.lower()
# Verifica se foi digitado apenas um caractere
if letra in 'aeiou':
    print("vogal")
elif letra in 'bcdfghjklmnopqrstvwxyz':
    print("consoante.")
else:
    print("É um símbolo.")