# Entrada do peso e da altura
peso = float(input("Digite o seu peso em kg: "))
altura = float(input("Digite a sua altura em metros: "))

# Cálculo do IMC
imc = peso / (altura * altura)

# Impressão do resultado
print(f"Seu IMC é {imc:.2f}")