primos = '2;'  # Começamos com o número 2, que é primo
for numero in range(3, 1000):  # range vai de 3 até 100 (inclusive)
    numero_primo = True
    for i in range(2, numero -1,1):  # verifica até a raiz quadrada de 'numero'
        if numero % i == 0:
            numero_primo = False
            break
    if numero_primo:
        primos += str(numero) + ";"
print(primos)
