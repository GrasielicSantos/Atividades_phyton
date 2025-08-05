# Inicialização de contadores e acumuladores
normal = 0
febril = 0
febre = 0
febre_alta = 0
soma_normal = 0
soma_febril = 0
soma_febre = 0
soma_febre_alta = 0
total_temperaturas = 0
total_pessoas = 0

# Leitura das temperaturas
while True:
    temp = float(input(f"Digite uma temperatura (ou -1 para sair)"))
    if temp == -1:
        print("Obrigado!")
        break
    total_temperaturas = total_temperaturas + temp
    total_pessoas = total_pessoas + 1

    if temp <= 37.2:
        normal += 1
        soma_normal += temp
        print("Temperatura normal")
    elif 37.2 > temp <= 38.0:
        febril += 1
        soma_febril += temp
        print("Estado febril")
    elif 38.0 < temp <= 39.0:
        febre += 1
        soma_febre += temp
        print("Com febre")
    else:
        febre_alta += 1
        soma_febre_alta += temp
        print("Com febre alta")

# Cálculo das médias
if total_temperaturas > 0:
    media_geral = total_temperaturas / total_pessoas
    media_normal = soma_normal / normal if normal > 0 else 0
    media_febril = soma_febril / febril if febril > 0 else 0
    media_febre = soma_febre / febre if febre > 0 else 0
    media_febre_alta = soma_febre_alta / febre_alta if febre_alta > 0 else 0

    print("\n------------------------- Resultados -----------------------------")
    print(f"Normal: {normal} pessoas - Média: {media_normal:.2f}°C")
    print(f"Estado febril: {febril} pessoas - Média: {media_febril:.2f}°C")
    print(f"Com febre: {febre} pessoas - Média: {media_febre:.2f}°C")
    print(f"Com febre alta: {febre_alta} pessoas - Média: {media_febre_alta:.2f}°C")
    print(f"Média geral de temperatura: {media_geral:.2f}°C")
    print("----------------------------obrigado por usar👌-------------------------")