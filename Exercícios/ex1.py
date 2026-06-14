def Xaté0(x):
    num = x
    while num > 0:
        print (num)
        num -= num

Xaté0(30)

lista = [10, 20, 10, 11, 26, 49]

def maior_número(lista):
    maior = 0
    for iten in lista:
        if iten > maior:
            maior = iten
    return (maior)

print (maior_número(lista))