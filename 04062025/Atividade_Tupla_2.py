# Listas para armazenar os dados
nomes = []
quantidades = []
precos_unitarios = []
# Entrada de dados para 10 produtos
for i in range(10):
    print(f"\nProduto {i+1}")
    nome = input("Nome do produto: ")
    quantidade = int(input("Quantidade: "))
    preco = float(input("Preço unitário: "))
    nomes.append(nome)
    quantidades.append(quantidade)
    precos_unitarios.append(preco)
# Calcular total da compra
total = 0
for i in range(10):
    total += quantidades[i] * precos_unitarios[i]
# Encontrar produto mais barato e mais caro
mais_barato = precos_unitarios[0]
produto_mais_barato = nomes[0]
mais_caro = precos_unitarios[0]
produto_mais_caro = nomes[0]
for i in range(1, 10):
    if precos_unitarios[i] < mais_barato:
        mais_barato = precos_unitarios[i]
        produto_mais_barato = nomes[i]
    if precos_unitarios[i] > mais_caro:
        mais_caro = precos_unitarios[i]
        produto_mais_caro = nomes[i]
# Calcular média de preços
soma_precos = 0
for preco in precos_unitarios:
    soma_precos += preco
media_preco = soma_precos / 10
# Listas com produtos abaixo da média e iguais/acima da média
abaixo_media = []
acima_ou_igual_media = []
for i in range(10):
    if precos_unitarios[i] < media_preco:
        abaixo_media.append(nomes[i])
    else:
        acima_ou_igual_media.append(nomes[i])
# Exibição dos resultados
print("\n--- RELATÓRIO DE COMPRAS ---")
print(f"Total da compra: R$ {total:.2f}")
print(f"Produto mais barato: {produto_mais_barato} (R$ {mais_barato:.2f})")
print(f"Produto mais caro: {produto_mais_caro} (R$ {mais_caro:.2f})")
print(f"Média dos preços unitários: R$ {media_preco:.2f}")
print("Produtos com preço abaixo da média:", abaixo_media)
print("Produtos com preço igual ou acima da média:", acima_ou_igual_media)

