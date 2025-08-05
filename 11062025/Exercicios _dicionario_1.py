palavras = {
    "azul": "Blue",
    "vermelho":"red",
    "amarelo":"Yellow",
    "preto":"Black",
    "branco": "White",
}
print("--"*40)# para fazer separação, bonitinha rs
while True:
    palavra = input("Informe a palavra a ser traduzida (ou '0' para sair): ")
    if palavra == '0':
        break
    if palavra in palavras:
        print(f"A tradução de '{palavra}' é '{palavras[palavra]}'.")
    else:
        print(f"A palavra '{palavra}' não foi encontrada no dicionário.")
print("**" * 40)

