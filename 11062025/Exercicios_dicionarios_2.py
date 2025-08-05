#Criar  um dicionario onde a chave é o nome da fruta e o valor é o preço por quilo.
#O usuário deve poder cadastrar 3 frutas, Depois, mostre o dicionario completo. 

frutas = {}# criar dicionario
print("--"*40)
print(f" cadastre o nome da fruta")# cadastrar o nome da fruta
print("--"*40)

for i in range(3):# laço de repetição
    
        nome = input(f"Digite o nome da {i+1}ª fruta: ")#adicionar 
        preco = float(input(f"Digite o preço por quilo da fruta '{nome}': R$ "))
        frutas[nome] = preco

        print("Frutas cadastradas e seus preços por quilo:")
        for fruta, preco in frutas.items():
            print(f"{fruta.title()}: R$ {preco} por kg")

