agenda = []
opcao = ""

while opcao != "5":
    print("=== AGENDA DE TAREFAS ===")
    print("1 - Inserir tarefa")
    print("2 - Excluir tarefa")
    print("3 - Alterar tarefa")
    print("4 - Mostrar agenda")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        data = input("Digite a data (DD/MM/AAAA): ")
        tarefa = input("Digite a descrição da tarefa: ")
        situacao = input("Situação (fazer, fazendo ou feito): ").lower()

        if situacao == "fazer" or situacao == "fazendo" or situacao == "feito":
            nova_tarefa = {"data": data, "tarefa": tarefa, "situacao": situacao}
            agenda.append(nova_tarefa)
            print("Tarefa adicionada com sucesso!\n")
        else:
            print("Situação inválida. Use: fazer, fazendo ou feito.\n")

    elif opcao == "2":
        if agenda == []:
            print("Agenda vazia.\n")
        else:
            i = 0
            for item in agenda:
                print(f"{i} - Data: {item['data']} | Tarefa: {item['tarefa']} | Situação: {item['situacao']}")
                i += 1
            entrada = input("Digite o número da tarefa que deseja excluir: ")
            if entrada.isdigit():
                indice = int(entrada)
                if indice >= 0 and indice < i:
                    del agenda[indice]
                    print("Tarefa excluída com sucesso!\n")
                else:
                    print("Índice fora do intervalo.\n")
            else:
                print("Entrada inválida. Digite apenas números.\n")

    elif opcao == "3":
        if agenda == []:
            print("Agenda vazia.\n")
        else:
            i = 0
            for item in agenda:
                print(f"{i} - Data: {item['data']} | Tarefa: {item['tarefa']} | Situação: {item['situacao']}")
                i += 1
            entrada = input("Digite o número da tarefa que deseja alterar: ")
            if entrada.isdigit():
                indice = int(entrada)
                if indice >= 0 and indice < i:
                    nova_data = input("Nova data (DD/MM/AAAA): ")
                    nova_tarefa = input("Nova descrição da tarefa: ")
                    nova_situacao = input("Nova situação (fazer, fazendo ou feito): ").lower()
                    if nova_situacao == "fazer" or nova_situacao == "fazendo" or nova_situacao == "feito":
                        agenda[indice] = {"data": nova_data, "tarefa": nova_tarefa, "situacao": nova_situacao}
                        print("Tarefa alterada com sucesso!\n")
                    else:
                        print("Situação inválida.\n")
                else:
                    print("Índice fora do intervalo.\n")
            else:
                print("Entrada inválida. Digite apenas números.\n")

    elif opcao == "4":
        if agenda == []:
            print("Agenda vazia.\n")
        else:
            print("\nAgenda de Tarefas:")
            i = 0
            for item in agenda:
                print(f"{i} - Data: {item['data']} | Tarefa: {item['tarefa']} | Situação: {item['situacao']}")
                i += 1
            print()

    elif opcao == "5":
        print("Encerrando programa...")

    else:
        print("Opção inválida. Tente novamente.\n")
