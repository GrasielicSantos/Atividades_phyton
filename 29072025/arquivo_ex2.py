nome_do_arquivo = "29072025\\exemplo.txt"
#Adicionando a um arquivo
with open (nome_do_arquivo,"a") as arquivo:
  arquivo.write("Linha adicionada ao final do arquivo.\n")

  #Abrindo o arquivo como somente leitura
  with open (nome_do_arquivo,"r") as arquivo:
    #Lendo o conteúdo do arquivo
    conteudo=arquivo.read()
    #imprimendo arquivo
    print(conteudo)