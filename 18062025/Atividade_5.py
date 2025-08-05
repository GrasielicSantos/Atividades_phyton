import sys  # Usado para encerrar o programa com exit()

def aplicar_desconto(preco, percentual):
    desconto = preco * (percentual / 100)
    return preco - desconto

# Solicita os dados do usuário
preco = float(input("Digite o preço do produto: R$ "))
percentual = float(input("Digite o percentual de desconto: "))

# Verifica se o percentual é válido
if percentual <= 0:
    print(f"Percentual inválido! Como não houve desconto, o valor a ser pago pelo produto é R$ {preco:.2f}")
    sys.exit()  # Encerra o programa
else:
    valor_com_desconto = aplicar_desconto(preco, percentual)
    print(f"Com {percentual}% de desconto, o valor a ser pago é R$ {valor_com_desconto:.2f}")