

dano = float(input('insira o dano: '))
multiplicador_de_dano = input('insira multiplicador: ')
custo = float(input('insira o custo: '))
multiplicador_de_custo = input('insira multiplicador de custo: ')

multiplicadores = {
    'u' : 1,
    'k' : 1000,
    'm' : 1000000,
    'b' : 1000000000,
    't' : 1000000000000
}

if multiplicador_de_dano in multiplicadores and multiplicador_de_custo in multiplicadores:
    _dano = dano * multiplicadores[multiplicador_de_dano]
    _custo = custo * multiplicadores[multiplicador_de_custo]

    custo_benefício = _dano / _custo

    prefixo = 'u'

    for _prefixo, item in multiplicadores.items():
        if custo_benefício >= item:
            prefixo = _prefixo
        else:
            break
    
    resultado = str(int(custo_benefício / multiplicadores[prefixo])) + prefixo
    print(f'o custo benefício deste upgrade é de {resultado}')

else: 
    print('multiplicadores não estão na lista, seu burro.')

while True:
    comand = input('comand bar: ')

    comands = ['calcular', 'break']

    if comand == 'break':
        break

