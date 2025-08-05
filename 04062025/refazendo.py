palavras=[]#criar a lista
print("digite uma palavra ou (digite '0' para sair).")#inserir palavras
while True:#comando de repetição
    palavra=input("digite uma palavra: ")
    if palavra =='0':
        break
palavras.append

if palavras:
    palavra= input("Digite a palavra para contagem:")#solicitar o que o usurio deseja contar
    
    quantidade = palavras.count(palavra)#conta as ocorrencia

    # Exibe o resultado
    print(f"A palavra '{palavra}' apareceu {quantidade} vez(es) na lista.")
else:
    print("Nenhuma palavra foi informada.")