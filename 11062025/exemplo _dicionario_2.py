supermercado = {#Variavel
    "cafe":15.00,
    "achocolatado":10.00,
    "pão":4.00,
    "Arroz":10.00
}
print("--"*40)
print(f"Itens para comprar: {supermercado.keys()}")# chave do produto
print(f"Itens para comprar: {supermercado.values()}")# valores do produto
print(f"Itens para comprar: {supermercado.items()}") # todos os itens - produto e valores
print("--"*40)# para fazer separação, bonitinha rs
for chave, valor in supermercado.items():
    print(f"O {chave} CustaR$ {valor}")# como vai aparecer na tela, pegando os valores.
print("--"*40) # para fazer a separação
while True:# cria loop infinito - Repetição
    produto = input("Informe o produto a ser pesquisado (escreva 'fim'para sair): ")
    if produto =='fim': #verificação -se o produto = a fim sai do programa
        break
    if produto in supermercado:# verificação se o produto digitado esta no supermercado
        print (f" O produto {produto} Custa R$ {supermercado[produto]}")#mostra o produto e o valor
    else:
        print (f"O produto{produto} não foi encontrado")# se digitar um produto que não esteja catalogado, vai aparecer não encontrado.
print("**"*40)