anotação = {
    'sequência 2^x % 11' : [1, 2, 4, 8, 5, 10, 9, 7, 3, 6], #sequência de 10 termos do 2^x modulo 11
}
sequencia_2ex = [1, 2, 4, 8, 5, 10, 9, 7, 3, 6]

base = 2
expoente = 1

def calcular_resto(expoente):
    deslocamento = expoente % 10
    return (sequencia_2ex[deslocamento])

print (f'resultado da letra a: {calcular_resto(expoente)}')

print(2026 % 11)
blablabla = 2026 % 11