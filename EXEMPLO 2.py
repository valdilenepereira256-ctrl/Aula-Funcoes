numerosPares = []
numerosImpares=[]

def ehPar(n):
    if n%2==0:
        return True
    else:
        return False

while True:
    n= int(input("digite um valor inteiro:"))
    if n==0:
        break
    else:
        if(ehPar(n)):
            numerosPares.append(n)
        else:
            numerosImpares.append(n)

print("Numeros pares digitados: ",numerosPares)
print("Numeros impares digitados:",numerosImpares)
print("Quantidade de Numeros Pares:",len(numerosPares))
print("Quantidade de Numeros Impares:",len(numerosImpares))

