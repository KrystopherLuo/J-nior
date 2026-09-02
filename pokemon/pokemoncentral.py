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

        self.typesadvantages = {
            "normal": {
                "offensive": {
                    "advantages": [],
                    "disadvantages": ["rock", "steel"],
                    "immune": ["ghost"]
                },
                "defensive": {
                    "advantages": [],
                    "disadvantages": ["fighting"],
                    "immune": ["ghost"]
                },
            },

            "fire": {
                "offensive": {
                    "advantages": ["grass", "ice", "bug", "steel"],
                    "disadvantages": ["fire", "water", "rock", "dragon"],
                    "immune": []
                },
                "defensive": {
                    "advantages": ["fire", "grass", "ice", "bug", "steel", "fairy"],
                    "disadvantages": ["water", "ground", "rock"],
                    "immune": []
                },
            },

            "water": {
                "offensive": {
                    "advantages": ["fire", "ground", "rock"],
                    "disadvantages": ["water", "grass", "dragon"],
                    "immune": []
                },
                "defensive": {
                    "advantages": ["fire", "water", "ice", "steel"],
                    "disadvantages": ["electric", "grass"],
                    "immune": []
                },
            },

            "electric": {
                "offensive": {
                    "advantages": ["water", "flying"],
                    "disadvantages": ["electric", "grass", "dragon"],
                    "immune": ["ground"]
                },
                "defensive": {
                    "advantages": ["electric", "flying", "steel"],
                    "disadvantages": ["ground"],
                    "immune": []
                },
            },

            "grass": {
                "offensive": {
                    "advantages": ["water", "ground", "rock"],
                    "disadvantages": [
                        "fire", "grass", "poison", "flying",
                        "bug", "dragon", "steel"
                    ],
                    "immune": []
                },
                "defensive": {
                    "advantages": ["water", "electric", "grass", "ground"],
                    "disadvantages": ["fire", "ice", "poison", "flying", "bug"],
                    "immune": []
                },
            },

            "ice": {
                "offensive": {
                    "advantages": ["grass", "ground", "flying", "dragon"],
                    "disadvantages": ["fire", "water", "ice", "steel"],
                    "immune": []
                },
                "defensive": {
                    "advantages": ["ice"],
                    "disadvantages": ["fire", "fighting", "rock", "steel"],
                    "immune": []
                },
            },

            "fighting": {
                "offensive": {
                    "advantages": ["normal", "ice", "rock", "dark", "steel"],
                    "disadvantages": ["poison", "flying", "psychic", "bug", "fairy"],
                    "immune": ["ghost"]
                },
                "defensive": {
                    "advantages": ["bug", "rock", "dark"],
                    "disadvantages": ["flying", "psychic", "fairy"],
                    "immune": []
                },
            },

            "poison": {
                "offensive": {
                    "advantages": ["grass", "fairy"],
                    "disadvantages": ["poison", "ground", "rock", "ghost"],
                    "immune": ["steel"]
                },
                "defensive": {
                    "advantages": ["grass", "fighting", "poison", "bug", "fairy"],
                    "disadvantages": ["ground", "psychic"],
                    "immune": []
                },
            },

            "ground": {
                "offensive": {
                    "advantages": ["fire", "electric", "poison", "rock", "steel"],
                    "disadvantages": ["grass", "bug"],
                    "immune": ["flying"]
                },
                "defensive": {
                    "advantages": ["poison", "rock"],
                    "disadvantages": ["water", "grass", "ice"],
                    "immune": ["electric"]
                },
            },

            "flying": {
                "offensive": {
                    "advantages": ["grass", "fighting", "bug"],
                    "disadvantages": ["electric", "rock", "steel"],
                    "immune": []
                },
                "defensive": {
                    "advantages": ["grass", "fighting", "bug"],
                    "disadvantages": ["electric", "ice", "rock"],
                    "immune": ["ground"]
                },
            },

            "psychic": {
                "offensive": {
                    "advantages": ["fighting", "poison"],
                    "disadvantages": ["psychic", "steel"],
                    "immune": ["dark"]
                },
                "defensive": {
                    "advantages": ["fighting", "psychic"],
                    "disadvantages": ["bug", "ghost", "dark"],
                    "immune": []
                },
            },

            "bug": {
                "offensive": {
                    "advantages": ["grass", "psychic", "dark"],
                    "disadvantages": ["fire", "fighting", "poison", "flying", "ghost", "steel", "fairy"],
                    "immune": []
                },
                "defensive": {
                    "advantages": ["grass", "fighting", "ground"],
                    "disadvantages": ["fire", "flying", "rock"],
                    "immune": []
                },
            },

            "rock": {
                "offensive": {
                    "advantages": ["fire", "ice", "flying", "bug"],
                    "disadvantages": ["fighting", "ground", "steel"],
                    "immune": []
                },
                "defensive": {
                    "advantages": ["normal", "fire", "poison", "flying"],
                    "disadvantages": ["water", "grass", "fighting", "ground", "steel"],
                    "immune": []
                },
            },

            "ghost": {
                "offensive": {
                    "advantages": ["psychic", "ghost"],
                    "disadvantages": ["dark"],
                    "immune": ["normal"]
                },
                "defensive": {
                    "advantages": ["poison", "bug"],
                    "disadvantages": ["ghost", "dark"],
                    "immune": ["normal", "fighting"]
                },
            },

            "dragon": {
                "offensive": {
                    "advantages": ["dragon"],
                    "disadvantages": ["steel"],
                    "immune": ["fairy"]
                },
                "defensive": {
                    "advantages": ["fire", "water", "electric", "grass"],
                    "disadvantages": ["ice", "dragon", "fairy"],
                    "immune": []
                },
            },

            "dark": {
                "offensive": {
                    "advantages": ["psychic", "ghost"],
                    "disadvantages": ["fighting", "dark", "fairy"],
                    "immune": []
                },
                "defensive": {
                    "advantages": ["ghost", "dark"],
                    "disadvantages": ["fighting", "bug", "fairy"],
                    "immune": ["psychic"]
                },
            },

            "steel": {
                "offensive": {
                    "advantages": ["ice", "rock", "fairy"],
                    "disadvantages": ["fire", "water", "electric", "steel"],
                    "immune": []
                },
                "defensive": {
                    "advantages": [
                        "normal", "grass", "ice", "flying", "psychic",
                        "bug", "rock", "dragon", "steel", "fairy"
                    ],
                    "disadvantages": ["fire", "fighting", "ground"],
                    "immune": ["poison"]
                },
            },

            "fairy": {
                "offensive": {
                    "advantages": ["fighting", "dragon", "dark"],
                    "disadvantages": ["fire", "poison", "steel"],
                    "immune": []
                },
                "defensive": {
                    "advantages": ["fighting", "bug", "dark"],
                    "disadvantages": ["poison", "steel"],
                    "immune": ["dragon"]
                },
            },
        }
        
    def create_random_params(self): #completamente aleatório, quero colocar parâmetros opcionais.
        dex_number = random.randint(1,151)

        wild_race = int(pokedex.import_race(dex_number)["id"])
        wild_level = random.randint(1, 100)
        wild_iv = [] 
        for i in range(6): 
            wild_iv.append(random.randint(0, 31))
        wild_ev = []
        for i in range(6): 
            wild_ev.append(0)

        wild_nature = random.choice(self.allnatures)

        return [wild_race, wild_level, wild_iv, wild_ev, wild_nature]
    #def create_wild_battle(): #adicionar nature
    def verify_pk(self, raceid, level, iv, ev, nature): #utilitário para verificar se uma sequência de parâmetros podem criar um pokemon. E ainda tem que colocar as races.
        print(f"{raceid, level, iv, ev, nature}")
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
        else: 
            print("erro na primeira verificação")
                        
    def create_pk(self, raceid, level, iv, ev, nature): #utilitário para criar pokemon.
        if self.verify_pk(raceid, level, iv, ev, nature):
            return Pokemon(raceid, level, iv, ev, nature)
        else: print("pokemon inválido")

    def create_random_pk(self):
        random_pk = self.create_pk(*self.create_random_params())
        random_pk.update_stats()
        return random_pk




    
        #criar um def learn que armazena dentro da classe as informações apenas dos moves usados pelo pokemon