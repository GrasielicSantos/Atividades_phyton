# Entrada do nome e idade
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))

# Verificação da idade
if idade > 70:
    print(f"{nome}, você tem direito a transporte público gratuito.")
else:
    print(f"{nome}, você ainda não tem direito a transporte público gratuito.")