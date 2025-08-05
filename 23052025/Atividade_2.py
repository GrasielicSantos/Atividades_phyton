# Entrada dos coeficientes
a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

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


