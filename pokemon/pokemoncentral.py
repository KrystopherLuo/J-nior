from pokemon import Pokemon
from pokedex import pokedex
import random

#pokemon central cuida dos wilds.
#raceid, level, iv, ev, nature
#todo pokemon é inicialmente wild até ser adicionado ao time ou pc de alguém.

class PokemonCentral:
    def __init__(self):
        self.dexlimit = 151
        self.allnatures = [
            "hardy",
            "lonely",
            "brave",
            "adamant",
            "naughty",
            "bold",
            "docile",
            "relaxed",
            "impish",
            "lax",
            "timid",
            "hasty",
            "serious",
            "jolly",
            "naive",
            "bashful",
            "rash",
            "quiet",
            "quirky",
            "modest",
            "calm",
            "gentle",
            "sassy",
            "careful",
            "mild"
        ]
    def create_random(self): #completamente aleatório, quero colocar parâmetros opcionais.
        dex_number = random.random(1,151)

        wild_race = pokedex.import_race(dex_number)
        wild_level = random.random(1, 100)
        wild_iv = [] 
        for i in range(6): 
            wild_iv.append(random.random(0, 31))
        wild_ev = []
        for i in range(6): 
            wild_ev.append(0)

        wild_nature = random.choice(self.allnatures)

        return [wild_race, wild_level, wild_iv, wild_ev, wild_nature]
    #def create_wild_battle(): #adicionar nature
    def verify_pk(self, raceid, level, iv, ev, nature): #utilitário para verificar se uma sequência de parâmetros podem criar um pokemon. E ainda tem que colocar as races.
        if isinstance(raceid, int) and 0 < raceid <= self.dexlimit and 0 < level <= 100 and nature in self.allnatures and isinstance(iv, list) and isinstance(ev, list) and len(iv) == 6 and len(ev) == 6:
            validiv = 0

            for i in iv:
                if isinstance(i, int) and 0 <= i <= 31:
                    validiv += 1

            if validiv == 6:
                validev = 0
                for i in ev:
                    if isinstance(i, int) and 0 <= i <= 255:
                        validev += 1
                    if validev == 6:
                        if 0 <= sum(ev) <= 255:
                            return True
                        
    def create_pk(self, raceid, level, iv, ev, nature): #utilitário para criar pokemon.
        if self.verify_pk(raceid, level, iv, ev, nature):
            return Pokemon(raceid, level, iv, ev, nature)




    
        #criar um def learn que armazena dentro da classe as informações apenas dos moves usados pelo pokemon