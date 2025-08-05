# Abre o arquivo nomes.txt para leitura
with open("nomes.txt", "r") as arquivo_origem:
    conteudo = arquivo_origem.read()

# Abre (ou cria) o arquivo copia.txt para escrita e grava o conteúdo
with open("copia.txt", "w") as arquivo_destino:
    arquivo_destino.write(conteudo)

print("Conteúdo copiado com sucesso para o arquivo copia.txt!")