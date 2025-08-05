#criando arquivo
nome_do_arquivo = "29072025\\exemplo4.txt"
#Escrevendo no arquivo
with open(nome_do_arquivo, "w") as arquivo:
    arquivo.write("Primeira\n")
    arquivo.write("segundo\n")
    arquivo.write("terceiro\n")
#abrindo arquivo
with open (nome_do_arquivo,"r")as arquivo:
    #linha toda
    linha=arquivo .readline()
    print(f"1:{linha}")
    #somente 5 caracteres
    linha =  arquivo.readline(5)
    print(f"2:{linha}")
    #somente 10 caracteres ou fim da linha
    linha = arquivo.readline(10)
    print(f"3:{linha}")
    #somente 10 caracteres ou fim da linha
    linha = arquivo.readline(10)
    print(f"4:{linha}")