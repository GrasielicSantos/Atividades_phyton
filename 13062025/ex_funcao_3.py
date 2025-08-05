
# MENU BONITO
import math
def mostrar_menu():
    print("*"*40)
    print("          BEM VINDO AO MENU")
    print("*"*40)
    print("Digite 0 para sair")
    print("1 - Calcular Baskara")
    print("2 - Calcular Área do quadrado")
    print("3 - Calcular Volume do cubo")
    print("4 - sair do programa")
    print("Escolha uma opção")
    print("*"*40)
while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("\n--- Cálculo de Bhaskara ---")
        a = float(input("Digite o valor de a: "))
        b = float(input("Digite o valor de b: "))
        c = float(input("Digite o valor de c: "))
        
        delta = b**2 - 4*a*c

        if delta < 0:
            print("Não existem raízes reais.")
        else:
            x1 = (-b + math.sqrt(delta)) / (2*a)
            x2 = (-b - math.sqrt(delta)) / (2*a)
            print(f"As raízes da equação são: x1 = {x1} e x2 = {x2}")

    elif opcao == "2":
        print("\n--- Cálculo da Área do Quadrado ---")
        lado = float(input("Digite o valor do lado do quadrado: "))
        area = lado * lado
        print(f"A área do quadrado é: {area}")

    elif opcao == "3":
        print("\n--- Cálculo do Volume do Cubo ---")
        aresta = float(input("Digite o valor da aresta do cubo: "))
        volume = aresta ** 3
        print(f"O volume do cubo é: {volume}")

    elif opcao == "4":
        print("Saindo do programa. Até logo!")
        break

    else:
        print("Opção inválida! Tente novamente.")

# Cálculo do delta (discriminante)
delta = b**2 - 4*a*c

if a == 0:
    print("Isso não é uma equação do 2º grau (a deve ser diferente de 0).")
elif delta < 0:
    print("A equação não possui raízes reais.")
else:
    raiz_delta = delta ** 0.5  # raiz quadrada de delta sem math.sqrt
    x1 = (-b + raiz_delta) / (2 * a)
    x2 = (-b - raiz_delta) / (2 * a)

    print("\nSoluções da equação:")
    print(f"x1 = {x1:.2f}")
    print(f"x2 = {x2:.2f}")