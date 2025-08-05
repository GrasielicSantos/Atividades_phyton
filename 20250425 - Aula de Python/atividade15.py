idade = int(input("Digite sua idade: "))

# Verificação da idade
if idade >= 18:
    possui_cnh = input("Você possui CNH? (sim/não): ")
    
    if possui_cnh == "sim":
        possui_veiculo = input("Você possui veículo? (sim/não): ")
        
        if possui_veiculo == "sim":
            print("Você é habilitado e possui um veículo.")
        else:
            print("Você é habilitado, mas não possui um veículo.")
    else:
        print("Você tem idade para ter CNH, mas não possui uma.")
else:
    print("Você ainda não tem idade para tirar a CNH.")