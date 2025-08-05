bancos=["Banco do Brasil" , "caixa", "Santander"]
print(bancos)
#Resultado:["Banco do Brasil","Caixa","santander"]
bancos[1] = "Itaú"
print (bancos)
#Resultado : ['Banco do Brasil', 'Itaú', 'Santander']
bancos[-1]= "c6"
print(bancos)
#Resultado: ['Banco do Brasil','Itaú','c6']
bancos = bancos + ["Bradesco", "Nunbank"]
print(bancos)
#Resultado: ['Banco do Brasil', 'Itau','C6','Bradesco','Nubank']
bancos += ["safra"]
print(bancos)
#Resultado: ['Banco do Brasil', 'Itaú','C6','Bradesco','Nubank','Safra']
