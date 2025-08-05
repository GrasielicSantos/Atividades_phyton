idade = 20
tem_carteira = True

if idade >= 18:
    if tem_carteira:
        print("pode dirigir")
    else:
        print("precisa tirar a carteira")
else:
    print("muito jovem para dirigir")