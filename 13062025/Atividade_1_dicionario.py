#- Criar um dicionário de contatos, que contém um dicionário de telefone e 
# e-mail de cada nome, cadastre cada nome, telefone e e-mail individualmente 
# até que a palavra “fim” seja digitada no nome, após a inserção dos dados, 
# imprimir a lista de contatos conforme exemplo:

#Exemplo:
#Nome: XYZ | Telefone: 11-98765-4321 | E-mail: xyz@gmail.com
#Nome: YZX | Telefone: 11-98765-1234 | E-mail: yzx@gmail.com
#Nome: ZXY | Telefone: 11-98765-6574 | E-mail: zxy@gmail.com

contatos = {}

while True:
    nome = input("Digite o nome (ou 'fim' para encerrar): ")
    if nome.lower() == "fim":
        break

    telefone = input(f"Digite o telefone de {nome}: ")
    email = input(f"Digite o e-mail de {nome}: ")

    contatos[nome] = {
        "telefone": telefone,
        "email": email
    }

# Impressão formatada dos contatos
print("-" * 30)
print("Lista de Contatos:")
for nome, info in contatos.items():
    print(f"Nome: {nome} | Telefone: {['telefone']} | E-mail: {info['email']}")
    print("-" * 30)