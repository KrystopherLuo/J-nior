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
starts = ('1.', "2.")
letters = ["qq", "cc", "aaaa"]
ending = ".top"

for start in starts:
    for letter in letters:
        for i in range(9999):
            link = start + letter + str(i) +ending
            print (link)
            pyperclip.copy(link)
            input("terminado?")