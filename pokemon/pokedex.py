import csv


class Pokedex:
    def __init__(self):
        self.pokedex = []
    def start(self):
        with open("gen01.csv", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)

            for item in leitor:
                self.pokedex.append(item)

    def import_race(self, id):
        with open("gen01.csv", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)

            for item in leitor:
                if int(item["id"]) == id:
                    return item
                #adicionar tratamento se ele terminar a lista sem achar nada. #adicionar buscadores aleatórios com filtro

pokedex = Pokedex()

pokedex.start()