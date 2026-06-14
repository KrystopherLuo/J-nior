import random
import json
#x = 'início: '

#número = 0

#while número < 5000:
#    resultado = (str(chr(número)))
#    print(resultado)
#    número = número + 1
#    x = x + resultado
#
#print(x)

#print(0,5)

#n = ['abacaxi', 'grande']
#elementos = ['água', 'fogo', 'terra', 'ar']
#table = [1, 2, 3, 4]

#table1 = [n, elementos, table]

#print (table1[1][0])
#def cor (color):
#    try:
#        valid_colors = ['preto', 'branco', 'verde']
#        if color in valid_colors:
#            print('está dentro')
#        else:
#            print("não está dentro")

#    except NameError:
#        print('Erro: Foi fornecida uma cor no lugar de uma string — Experimente por aspas no parâmetro da função cor.')
#    except TypeError as e:
#        print (f'Erro: Tipo de dado incorreto: {e}')
#    except Exception as e:
#        print(f"ERRO inesperado: {type(e).__name__}: {e}")

#cor('preto')
#cor(preto)
# ultimo_numero = 0

# class Casa:
#     def __init__(self,numero, tamanho, cor, quantidade_janelas):
#         self.numero = numero
#         self.tamanho = tamanho
#         self.cor = cor
#         self.quantidade_janelas = quantidade_janelas

#     def house_factory1(self, vezes, tamanho, cor, quantidade_janelas):
#         global ultimo_numero
#         for i in range(vezes):
#             ultimo_numero += 1
#             nova_casa = 'casa' + str(ultimo_numero)
#             bairro[nova_casa] = Casa(ultimo_numero, tamanho, cor, quantidade_janelas)
#         printar('10')

# bairro = {
#     'casa1' : Casa(1, 100, 'preto', 5)
# }
# print(bairro['casa1'].cor)
# ultimo_numero += 1


# #cores = ['branco', 'preto', 'amarelo', 'azul']

# #teste número 1:
# bairro['casa2'] = Casa(2, 120, 'amarela', 4)
# print(bairro['casa2'].cor)
# ultimo_numero += 1

# #teste número 2, chaves com variáveis:
# casa3 = 'casa3'
# bairro[casa3] = Casa(3, 121, 'amarela', 4)
# print (bairro['casa3'].tamanho)
# ultimo_numero += 1

# #teste número 3, se referir aos valores com loop.
# def house_factory(vezes, tamanho, cor, quantidade_janelas):
#     global ultimo_numero
#     for i in range(vezes):
#         ultimo_numero += 1
#         nova_casa = 'casa' + str(ultimo_numero)
#         bairro[nova_casa] = Casa(ultimo_numero, tamanho, cor, quantidade_janelas)
#         #for valor in bairro.values():
            

# house_factory(5, 125, 'verde', 6)

# print(bairro['casa4'].quantidade_janelas)
# print(bairro['casa5'].quantidade_janelas)
# print(bairro['casa6'].quantidade_janelas)
# print(bairro['casa7'].quantidade_janelas)
# print(bairro['casa8'].quantidade_janelas)

# bairro['casa1'].house_factory1(5, 125, 'preto', 6)
# print(bairro)
# print(bairro['casa9'].cor)

#def roulette(player_color):
#    num = random.randint(1,37)

#    if num <= 18:
#        num_color = 'black'
#    elif num <=37:
#        num_color = 'white'
#    else:
#        num_color = 'green'

#    if num_color == player_color:
#        result = True
#    else:
#        result = False
#    return result

#for i in range(50):
#    if roulette('black'): 
#        print('aposta correta ')
#    else:
#        print('aposta incorreta')

#dados = []
#dados.append(['preto', 'branco'])
#dados.append(['azul', 'vermelho'])

#print(dados[0][1])
#abacaxi = True
#nome = ['valor 1', 'valor 2', 15, abacaxi]

#with open ('texto.txt', 'a') as file:
#    file.write(f'{nome}\n')

# json_string = """{
# "nome" : "joão",
# "idade" : 18,
# "habilitação" : false
# }"""

# dados = json.loads(json_string)
# print(dados['habilitação'])

# dados2 = {
#     'nome' : 'pedro',
#     'idade' : 32
# }

# var2 = json.dumps(dados2)
# print(type(var2))]

json_person = {
    "nome" : "daniel",
    'sobrenome' : 'molo',
    "idade" : 31,
}
person = json.dumps(json_person)

for i in range(7):
    print(person[i])

python_person = {
    "nome" : "daniel",
    "sobrenome" : "molo",
    "idade" : 31,
}
person_test2 = str(python_person)
print(person)
print(person_test2) 


minha_table11 = {
    "nome" : "daniel",
    'sobrenome' : 'molo',
    "idade" : 31,
}
print(minha_table11)
print(minha_table11.items())

minha_table2 = []

class roulete:
    def __init__(self):
        self.colors = ['platinum', 'diamond', 'pearl']

minha_table2.append(roulete())
print(minha_table2[0].colors)