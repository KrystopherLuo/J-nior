import pyperclip

minha_variavel = "Texto que vai para o clipboard"
pyperclip.copy(minha_variavel)

#import csv

#pokedex = {}

#with open("gen01.csv", encoding="utf-8") as arquivo:
#leitor = csv.DictReader(arquivo)

#print(leitor.fieldnames)

#for item in leitor:
    #pokedex[item["name"]] = item

    #print(pokedex)

    #team = ['', "a", '', '', '', '', ]

    #print(team)

    #a = True
    #a = a*0

    #if a:
    #print(f"True em a: {a}")
    #else:
    #print(f"False em a: {a}")
a = ["1"]
b = a

print(b)
a.append("2")
print(b)

var1 = ("A", "B")

for i in range(2):
    print (f"{var1[0]} bateu em {var1[1]}")
    var1 = (var1[1], var1[0])

a = [1, 2, 3, 4]

def somar1(lista):
    for i in lista:
        i +=1

somar1(a)

print(a)