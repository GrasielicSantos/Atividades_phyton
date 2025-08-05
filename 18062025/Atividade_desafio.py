import string

def senha_valida(senha):
    if len(senha) < 8:
        return False

    tem_maiuscula = False
    tem_minuscula = False
    tem_numero = False
    tem_especial = False

    for caractere in senha:
        if caractere.isupper():
            tem_maiuscula = True
        elif caractere.islower():
            tem_minuscula = True
        elif caractere.isdigit():
            tem_numero = True
        elif caractere in string.punctuation:
            tem_especial = True

    return tem_maiuscula and tem_minuscula and tem_numero and tem_especial

# Loop até o usuário digitar uma senha válida
print("=="*50)
while True:
    senha = input("Digite sua senha: ")

    if senha_valida(senha):
        print("Senha válida!")
        break
    else:
        print("Senha inválida! Tente novamente...")
print("=="*50)