from moves import moves
from pokemon import Pokemon #precisa importar o pokemon pra comparar se um item recebido é um pokemon realmente.

import random

class Trainer:
    def __init__(self, nick, battlecentral, pokemoncentral):
        self.nick = nick
        self.team = []
        self.money = 1000

        
        self.battle_central = battlecentral
        self.pokemon_central = pokemoncentral

        self.box = []

        self.npc_battle_requests = []
        
    def battle_challenge(self, challenged):
        self.battle_central.battle(self, challenged)

    def choice_move(self, pokemon): 
        selected = random.choice(pokemon.moves)
        return selected

    def choice_turn_action(self):
        while True:
            actions = ["attack", "run", "capture", "switch"]
            print(actions)
            action = "attack"
            if action in actions:
                if action == "attack":
                    params = self.choice_move(self.team[0])

                    return action, params

    def battle_request(self):      
        return self.respond_request()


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
                self.team[pkteamindex-1].owner_name = self.nick
                print(self.team)
                break
            else:
                pkorraceid = self.pokemon_central.create_pk(pkorraceid, level, iv, ev, nature)

                if not isinstance(pkorraceid, Pokemon):
                    print("erro em receive_pokemon do arquivo trainer.py.")
                    break

    def get_firstpk(self):
        return self.team[0]

        

    def swap_pokemon(self, slot1, slot2): #slot1 e 2 tem que ser números de 1 a 6
            
        if 0 < slot1 <= 6 and 0 < slot2 <= 6: #arrumar o tratamento dos slots.
                
            slot1pk = self.team[slot1-1]
            slot2pk = self.team[slot2-1]

            slot1pk.teamindex = slot2
            slot2pk.teamindex = slot1 #tem que fazer o pk saber o index e trocar a arquitetura antiga de dict

            self.team[slot1-1] = slot2pk
            self.team[slot2-1] = slot1pk

    def battle_swap_pokemon(self):
        isalivereturn = self.isalive()
        if isalivereturn[0]:
            self.swap_pokemon(1, random.choice(self.isalive()[2]).teamindex)
        else:
            print("não há pokemons vivos para serem trocados.")

    def isalive(self):
        alivepk_quantity = 0
        alivepk = []
        for pokemon in self.team:
            if pokemon.stats["hp"] > 0:
                alivepk_quantity +=1
                alivepk.append(pokemon)

        if alivepk_quantity > 0:
            return True, alivepk_quantity, alivepk
        else:
            return False, alivepk_quantity, alivepk

    def able_to_battle(self):
        alive = False
        for pokemon in self.team:
            if pokemon.stats["hp"] > 0:
                alive = True
                break
        return alive

    def wild_battle(self, zone):
        self.battle_challenge(self.battle_central.create_wild_battle) #colocar esse battlecentral como variável da classe do trainer

        #continuidade pro método de pc

class Player(Trainer):
    def __init__(self, nick, battlecentral, pokemoncentral):
        super().__init__(nick, battlecentral, pokemoncentral)

        self.money = 1000
        self.triggers =  {

        }
    def choice_move(self, pokemon):

        print(pokemon.moves)

        selected_move = input("Digite o nome ou o número de um movimento do seu pokemon. ")

        if selected_move in pokemon.moves:
            return selected_move
        else:
            while True:
                try:
                    selected_move_number = int(selected_move)
                except ValueError:
                        print("Escolha um número para seu movimento. ")

                if 0 < selected_move_number <= len(pokemon.moves): #de 1 a 4, quem controla isso é o appendmove e removemove do player.
                    return pokemon.moves[selected_move_number-1]
                else:
                    print("Escolha um índice de movimento entre 1 e 4. ")

    def choice_pokemon(self): #retorna o index, não o pokemon

        while True:
            try:
                selected = int(input("escolha um número do index de algum pokemon do seu time"))
                if 1<= selected <= len(self.team):
                    return selected
            except ValueError:
                print("escolha um número inteiro válido")

    def choice_alive_pokemon(self):
        if self.isalive()[0]:
            while True:
                choiced = self.choice_pokemon()
                if self.team[choiced-1].stats["hp"] > 0:
                    return choiced
                else:
                    print("erro, escolha um pokemon vivo.")

    def battle_swap_pokemon(self):
        self.swap_pokemon(1, self.choice_alive_pokemon())

    def choice_turn_action(self):
        while True:
            actions = ["attack", "run", "capture", "switch"]
            print(actions)
            action = input("selecione uma ação entre as citadas acima. ")
            if action in actions:
                params = None
                if action == "attack":
                    params = self.choice_move(self.team[0])

                return action, params

    def respond_request(self):
 #tirar esse negócio de request.
        response = input("você aceita o pedido de batalha? Se sim, digite 1, se não, digite 0.")
        
        if int(response) == 1:
            return True
        else: 
            return False

class NPC(Trainer):
    def __init__(self, nick, battlecentral, pokemoncentral):
        super().__init__(nick, battlecentral, pokemoncentral)
        self.payment = 1000

    def choice_move(self, pokemon):
        selected = random.choice(pokemon.moves)
        return selected

    def choice_pokemon(self):
        choiced = random.choice(self.team)
        return choiced.teamindex

    def choice_alive_pokemon(self):
        choiced = random.choice(self.isalive()[2])
        return choiced.teamindex

    def respond_request(self):
        return True
