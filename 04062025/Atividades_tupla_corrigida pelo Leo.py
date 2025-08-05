lista_nome= []
lista_p1= []
lista_p2= []
lista_media= []
lista_situacao=[]
media_p1=[]
media_p2=[]
#******************
ciclos=2
for i in range( ciclos):
    nome= str(input("Digite o seu nome:"))
    p1 = float (input("Digite nota 1"))
    p2 = float (input("Digite nota 2"))
    lista_nome.append(nome)
    lista_p1.append(p1)
    lista_p2.append(p2)
for i in range(ciclos):
    media=(lista_p1[i]+ lista_p2[i])/2
    lista_media.append(media)
    if media>=7:
        lista_situacao.append("aprovado")
    else:
        lista_situacao.append("reprovado")
print(f"o aluno{lista_nome[i]}, nota p1:{lista_p1[i]},nota p2:{lista_p2[i]},media: {lista_media[i]}:{lista_situacao}")
for i in range(ciclos):
    media_p1+=lista_p1[i]
    media_p2+=lista_p2[i]
media_p1= media_p1/(ciclos)
media_p2= media_p2/(ciclos)
print(f"media da prova p1:{media_p1}")
print(f"media da prova p2:{media_p2}")