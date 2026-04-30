numerosNegativos = []
numerosPositivos=[]

def ehPositivo(n):
    if n>0:
        return True
    else:
        return False

while True:
    n= int(input("digite um valor inteiro: "))
    if n==0:
        break
    else:
        if(ehPositivo(n)):
            numerosPositivos.append(n)
        else:
            numerosNegativos.append(n)

print("Numeros positivos digitados: ",numerosPositivos)
print("Numeros negativos digitados:",numerosNegativos)
print("Quantidade de Numeros Positivos:",len(numerosPositivos))
print("Quantidade de Numeros Negativos:",len(numerosNegativos))

