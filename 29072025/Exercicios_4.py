#crie programa em python que permita ao usuario digitar nomes e notas finais de diversos alunos, salvando essas informações em u  arquivo.txt O programa continuara até o usuario digitar"sair" no nome.
# Abre (ou cria) o arquivo para escrita
with open("alunos.txt", "w") as arquivo:
    print("**"*30)
    while True:
        nome = input("Digite o nome do aluno (ou 'sair' para encerrar): ")
        if nome.lower() == "sair":
            print("Encerrando o programa...")
            break
        nota = input(f"Digite a nota final de {nome}: ")
        # Escreve os dados no arquivo
    
        arquivo.write(f"{nome} - Nota: {nota}\n")