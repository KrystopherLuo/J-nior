import csv

pokedex = {}

with open("gen01.csv", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)

    print(leitor.fieldnames)

    for item in leitor:
        pokedex[item["name"]] = item

print(pokedex)

team = ['', "a", '', '', '', '', ]

print(team)

team[7] = "b"

print(team)