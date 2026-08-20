from ast import While

from moves import moves
from pokemon import Pokemon

class Trainer:
    def __init__(self, nick, battlecentral, pokemoncentral, controller):
        self.nick = nick
        self.team = []
        self.controller = controller()

        
        self.battle_central = battlecentral
        self.pokemon_central = pokemoncentral

        self.box = []

        self.npc_battle_requests = []
        
    def battle_challenge(self, challenged):
        self.battle_central.battle(self, challenged)

    def select_attack(self, pokemon): 
        #idealmente o pokemon é o que tá em battle e quem garante é o battle.py, 
        # não controlo aqui pra poder usar essa função pra o negócio de esquecer e aprender.

        return self.controller.choice(pokemon)

    def battle_request(self):      
        return self.controller.respond_request()


    def receive_pokemon(self, pokemon_or_raceid=None, level=None, iv=None, ev=None, nature=None): #pokemon tem que ser um membro da classe pokemon
        pkorraceid = pokemon_or_raceid
        while True:
            if isinstance(pkorraceid, Pokemon):
                pkorraceid.update_stats() #aí todo o bagulho de raça tem que acontecer dentro desse refresh que vai servir tanto pra curar quanto pra atualizar. E o stat de hp tem que guardar o max e o atual.
                #pokemon.iswild = False
                self.team.append(pkorraceid)



                pkteamindex = len(self.team)

                self.team[pkteamindex-1].teamindex = pkteamindex
                self.team[pkteamindex-1].iswild = False
                print(self.team)
                break
            else:
                pkorraceid = self.pokemon_central.create_pk(pkorraceid, level, iv, ev, nature)

                if not isinstance(pkorraceid, Pokemon):
                    print("erro em receive_pokemon do arquivo trainer.py.")
                    break

        

    def swap_pokemon(self, slot1, slot2): #slot1 e 2 tem que ser números de 1 a 6
            
        if 0 < slot1 <= 6 and 0 < slot2 <= 6: #arrumar o tratamento dos slots.
                
            slot1pk = self.team[slot1-1]
            slot2pk = self.team[slot2-1]

            slot1pk.teamindex = slot2
            slot2pk.teamindex = slot1 #tem que fazer o pk saber o index e trocar a arquitetura antiga de dict

            self.team[slot1-1] = slot2pk
            self.team[slot2-1] = slot1pk

    def isalive(self):
        alivepk = 0
        for pokemon in self.team:
            if pokemon.stats["hp"] >=0:
                alivepk +=1

        if alivepk > 0:
            return True, alivepk
        else:
            return False, alivepk

    def wild_battle(self, zone):
        self.battle_challenge(self.battle_central.create_wild_battle) #colocar esse battlecentral como variável da classe do trainer

        #continuidade pro método de pc