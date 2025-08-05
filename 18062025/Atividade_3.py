def converter_celsius_para_fahrenheit(celsius):
    return celsius * 1.8 + 32

# Solicita a temperatura ao usuário
temperatura_celsius = float(input("Digite a temperatura em Celsius: "))

# Chama a função para converter
temperatura_fahrenheit = converter_celsius_para_fahrenheit(temperatura_celsius)

# Exibe o resultado
print("**"*50)
print(f"A temperatura em Fahrenheit é: {temperatura_fahrenheit:.2f}°F")
print("**"*50)