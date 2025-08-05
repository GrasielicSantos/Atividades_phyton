import math
#FUNÇÃO SOMA
def soma(n1,n2):
        soma=n1+n2
        return soma
#FUNÇÃO SUBTRAÇÃO
def subtracao(n1,n2):
        sub= n1-n2 
        return sub#
#fUNÇÃO MULTIPLICAÇÃO
def multiplicacao(n1,n2):
        mult= n1*n2
        return mult
#FUNÇÃO DIVISÃO
def divisao(n1,n2):
        div=n1/n2
        return div
#FUNÇÃO RESTO DE DIVISÃO
def restoDaDivisao(n1,n2):
        restd=n1%n2
        return restd
#VALOR INTEIRO DA DIVISÃO
def valorInteiroDaDivisao(n1,n2):
        vint=n1//n2
        return vint
#RAIZ QUADRADA
def raizQuadrada(n1,n2):
        raiz= math.sqrt(n1+n2)
        return raiz
def exponencial(n1,n2):
        exp=n1**n2
        return exp

#CODIGO PRINCIPAL
print('Bem vindo a calculadora')
num1=int(input('digite o primeiro numero:'))
num2=int(input('digite o segundo numero:'))
op = int(input('Digite 1 para somar - 2 para subtrair- 3 para multiplicar - 4 dividir - 5 resto da divisão - 6 valor inteiro -7 raiz quadrada - 8 exponencial'))
if op ==1:
        print(f'O valor de soma{num1}+{num2}={soma(num1,num2)}')
elif op ==2:
        print(f'O valor da subtração{num1}-{num2}={subtracao(num1,num2)}')
elif op ==3:
        print(f'O valor da multiplicação{num1}*{num2}={multiplicacao(num1,num2)}')
elif op ==4:
        print(f'O valor da Divisão {num1}/{num2}={divisao(num1,num2)}')
elif op ==5:
        print(f'O valor do Resto da divisão{num1}%{num2}={restoDaDivisao(num1,num2)}')
elif op ==6:
        print(f'O valor da valor Inteiro da Divisão {num1}//{num2}={valorInteiroDaDivisao(num1,num2)}')
elif op ==7:
        print(f'O valor da Raiz Quadrada √ ({num1} + {num2})={raizQuadrada(num1,num2)}')
elif op ==8:
        print(f'O valor do exponencial{num1}**{num2}={exponencial(num1,num2)}')
else:
        print('Comando invalido!!')