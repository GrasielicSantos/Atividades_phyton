# Programa para controle de consumo de um reservatório

# Entrada das dimensões do reservatório (em centímetros)
altura = float(input("Digite a altura do reservatório (em cm): "))
comprimento = float(input("Digite o comprimento do reservatório (em cm): "))
largura = float(input("Digite a largura do reservatório (em cm): "))
consumo_diario = float(input("Digite o consumo médio diário (em litros/dia): "))

# Cálculo do volume total em cm³
volume_cm3 = altura * comprimento * largura

# Conversão de cm³ para litros (1 litro = 1000 cm³)
capacidade_litros = volume_cm3 / 1000

# Cálculo da autonomia em dias
autonomia_dias = capacidade_litros / consumo_diario

# Classificação do consumo
if autonomia_dias < 2:
    classificacao = "Consumo elevado"
elif autonomia_dias >= 2 and autonomia_dias <= 7:
    classificacao = "Consumo moderado"
else:
    classificacao = "Consumo reduzido"

# Saída dos resultados
print("\nResultados")
print(f"Capacidade total do reservatório: {capacidade_litros:.2f} litros")
print(f"Autonomia do reservatório: {autonomia_dias:.2f} dias")
print(f"Classificação do consumo: {classificacao}")