import random
import csv

#Eu quero que os npc possam dar um request no player e que sejam tratados como trainers.
#preciso criar um sistema pra batalhas wild e captura de pokemon wild.
#preciso ajustar o bagulho da race, pqp.
#tá dando alguns erros porque a pokedex é global
#adicionar um pop no selectable quando um pokemon morre.

pokedex = []

with open("gen01.csv", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)

    for item in leitor:
        pokedex.append(item)
    print(pokedex)
    print(f'venusaur: {pokedex[3]}')

class Game:
    def __init__(self):
        self.gamerules = {

        }
        self.active_players = {

        }
        self.battlecentral = BattleCentral()
        self.pokemoncentral = PokemonCentral()

    def create_player(self, nick): #starter
        if not nick in self.active_players:
            self.active_players[nick] = Trainer(nick, self.battlecentral, self.pokemoncentral)

            return self.active_players[nick]

    def start(self): # o jogo tem que rodar aqui.

        player = self.create_player("ash") #o jogo é pra ser singleplayer, sei nem porque adicionei coisa de duelo, mas vai servir pra fazer os npc de qualquer forma.
        npc = self.create_player("gary")

        charizard = Pokemon(6, 80, [31, 31, 31, 31, 31, 31], [0, 0, 0, 0, 0, 0], False)
        venusaur = Pokemon(3, 80, [31, 31, 31, 31, 31, 31], [0, 0, 0, 0, 0, 0], False)

        player.receive_pokemon(charizard)
        npc.receive_pokemon(charizard)

        player.receive_pokemon(venusaur)
        npc.receive_pokemon(venusaur)

        player.battle_challenge(npc)

        commands = []
        commands_functions = {
            "" : "s"
        }

        #while True:
        #    command = player.command






class Trainer:
    def __init__(self, nick, battlecentral, pokemoncentral):
        self.nick = nick
        self.team = {
            "slot1" : '',
            "slot2" : '',
            "slot3" : '',
            "slot4" : '',
            "slot5" : '',
            "slot6" : '',

        }

        self.battle_central = battlecentral
        self.pokemon_central = pokemoncentral

        self.box = []

        self.npc_battle_requests = []

    def get_team(self,):
        team = []
        for i in range(1, 7):
            pokemon = self.team["slot" + str(i)]
            if isinstance(pokemon, Pokemon):
                team.append(pokemon)
        return team
    def battle_request(self, challenger): 
        response = input("você aceita o pedido de batalha? Se sim, digite 1, se não, digite 0.")

        if int(response) == 1:
            return True
        else: 
            return False
        
    def battle_challenge(self, challenged):
        self.battle_central.battle(self, challenged)

    def select_attack(self, pokemon):
        print(pokemon.moves)
        selected_move = input("Digite o nome ou o número de um movimento do seu pokemon.")
        if selected_move in pokemon.moves:
            return selected_move
        else:
            try:
                selected_move_number = int(selected_move)
            except ValueError:
                print("erro qualquer, depois coloco uma mensagem")
            if 0 < selected_move_number <= 4: #de 1 a 4
                return pokemon.moves[selected_move_number-1]
            else:
                print("erro qualquer")


    def receive_pokemon(self, pokemon): #pokemon tem que ser um membro da classe pokemon
        pokemon.refresh_stats() #aí todo o bagulho de raça tem que acontecer dentro desse refresh que vai servir tanto pra curar quanto pra atualizar. E o stat de hp tem que guardar o max e o atual.
 
        verifiedslot = 1
        while not verifiedslot == 7:
            checkingslot = "slot" + str(verifiedslot)
            if not self.team[checkingslot]:
                self.team[checkingslot] = pokemon
                return
            verifiedslot += 1

    def swap_pokemon(self): #tem que já ter sido verificado se tem alguém vivo, na verdade vou mudar. 
        choisable_pokemon = []
        for pokemon in self.get_team(): #tenho que tirar esse getteam depois
            if pokemon.isalive():
                choisable_pokemon.append(pokemon)
        if not choisable_pokemon == []:
            for pokemon in choisable_pokemon:
                print(pokemon.race)
            choised_index = int(input("Treinador, escolha o número de um dos pokemons vivo do seu time descritos acima.")) #depois coloco tratamento
            choised_pokemon = choisable_pokemon[choised_index-1]
            return choised_pokemon, True
        else:
            return None, False
            
        print

    def wild_battle(self, zone):
        self.battle_challenge(battlecentral.create_wild_battle) #colocar esse battlecentral como variável da classe do trainer

        #continuidade pro método de pc

class BattleCentral:
    def __init__(self):
        pass
    def battle(self, player1, player2):
        response = player2.battle_request(player1)
        if response:

            player1_battlepk = player1.team["slot1"]
            player2_battlepk = player2.team["slot1"]

            print("=======Batalha aceita.=======")

            while True:
            
                player1_move = player1.select_attack(player1_battlepk)
                player2_move = player2.select_attack(player2_battlepk) #colocar script da batalha

                if player2_battlepk.stats["speed"] > player1_battlepk.stats["speed"]:
                    self.attack(player2_battlepk, player1_battlepk, player2_move)
                    print(player1_battlepk.stats["hp"])

                    if self.deathprotocol(player1, player1_battlepk, player2):
                        self.end_battle(player2)
                        break
                else:
                    self.attack(player1_battlepk, player2_battlepk, player1_move)
                    print(player2_battlepk.stats["hp"])

                    if self.deathprotocol(player2, player2_battlepk, player1):
                        self.end_battle(player1)
                        break

    def end_battle(self, winner):
        print(f"{winner.nick} ganhou a batalha")

    def deathprotocol(self, chekingplayer, chekingpokemon_slot, possiblewinner): #o death protocol funciona pra verificar se o pokemon em batalha morreu e, se sim, requisitar uma troca e encerrar a batalha se estiver todo mundo morto.
        if not chekingpokemon_slot.isalive(): #trocar player1 por verificado e atacante

            swap_tuple = chekingplayer.swap_pokemon()
            if swap_tuple[1]: #ou seja, se tinha alguém pra trocar
                chekingpokemon_slot = swap_tuple[0]
                return False
            else: #se não tinha alguém pra trocar
                self.end_battle(possiblewinner) #decreta a vitória do possiblewinner. o end battle tem que fazer alguma coisa e eu preciso colocar algum segundo pokemon aqui também.
                return True #o retorno é sobre se a batalha finalizou.
            return False

    def attack(self, attacker, rival, move): #não sei se o ideal é isso estar aqui ou no battlemanager.
        move_power = moves[move] #eu deveria mudar o nome desse dict pra "moves_powerS"
        
        attack_power = 2 * attacker.level / 5 + 2 * move_power * attacker.stats['attack'] / rival.stats['defense'] / 50 + 2 #falta adicionar modificador
        
        rival.stats["hp"] -= attack_power
        print(attack_power)

    def isdead(self):
        pass

            #if challenger.pokemon #como se referir ao pokemon que está na batalha?

class PokemonCentral:
    def __init__(self):
        pass
    def create_random(): #completamente aleatório
        dex_number = random.random(1,151)

        wild_race = import_race(dex_number)
        wild_level = random.random(1, 100)
        wild_iv = [] 
        for i in range(6): 
            wild_iv.append(random.random(0, 31))
        wild_ev = []
        for i in range(6): 
            wild_ev.append(0)

        return [wild_race, wild_level, wild_iv, wild_ev]
    def create_wild_battle():
        Pokemon(*self.create_random(), True)

    #def artificial_create

class Pokemon: #alive
    def __init__(self, raceid, level, iv, ev, iswild): #moves eu coloco depois, no momento só tackle e quick attack pra todo mundo
        self.race = "venusaur"
        self.raceid = raceid-1 #lembrando que aqui tamo subtraindo 1 pra usar na table sem estresse.

        self.level = 80

        self.iswild = iswild

        self.stats = {
            "hp" : 0,
            "attack" : 0, 
            "defense" : 0,
            "spattack" : 0,
            "spdefense" : 0,
            "speed" : 0,
        }

        self.iv = {
            "hp" : 31,
            "attack" : 31, 
            "defense" : 31,
            "spattack" : 31,
            "spdefense" : 31,
            "speed" : 31,
        }
        self.ev = {
            "hp" : 255,
            "attack" : 120, 
            "defense" : 0,
            "spattack" : 120,
            "spdefense" : 0,
            "speed" : 0,
        }

        self.moves = ["quick attack", "tackle", "", ""]
    def select_attack(self): #acho que isso é obsoleto agora.

        if self.iswild:
            move_command = random.random(1, 2)
        else:
            move_command = input("coloque seu move ou o número do move: ")

        try:
            move_command_int = int(move_command) 

            if 0 < move_command_int <= 4:
                move = self.moves[move_command_int - 1]

                return move
        except ValueError:
            pass

        if isinstance(move_command, str):
            index = 0
            for i in self.moves:
                if i == move_command:
                    break
                index += 1
            if not index == 4:
                move = self.moves[index]

                return move
            
    def isalive(self):
        if self.stats["hp"] > 0:
            return True
        else:
            return False
        
    def battle_request(self, challenger):
            #response = True
        return True
    def refresh_stats(self):
        update_stats(self)
    
        #criar um def learn que armazena dentro da classe as informações apenas dos moves usados pelo pokemon

def calculate_hp(pokemon):

    print(f'charizard2: {pokedex[6]}')

    hp = ((2 * int(pokedex[pokemon.raceid]['hp']) + pokemon.iv["hp"] + (pokemon.ev["hp"]/4)) * pokemon.level / 100) + pokemon.level + 10
    print(hp) #posso temporariamente carregar toda a pokedex ou posso criar uma função get pra isso.
    return hp

def calculate_stats(pokemon, stat):
    stat = ((2 * int(pokedex[pokemon.raceid][stat]) + pokemon.iv[stat] + (pokemon.ev[stat]/4)) * pokemon.level / 100) + 5
    print(stat)
    return stat

def update_stats(pokemon):
    level = pokemon.level
    hp = pokemon.stats["hp"]
    pokemon.stats['hp'] = calculate_hp(pokemon)
    print(f'hp = {pokemon.stats['hp']}')

    for key, value in pokemon.stats.items():
        pokemon.stats[key] = calculate_stats(pokemon, key) 
        print(f'{key} = {pokemon.stats[key]}')

def import_race(id):
    with open("gen01.csv", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)

        for item in leitor:
            if item["id"] == id:
                return item

moves = {
    "quick attack" : 50000,
    "tackle" : 40,
}


def battle(pokemon1, pokemon2): #acho que esse nome genérico não vai dar problema agora mas depois vou deletar de qualquer forma.
    #if not pokemon2.stats["hp"] == 0 and not pokemon2.stats["hp"] == 0:
    #    alive = True

    def nobody_dies():
        if pokemon1.stats["hp"] <= 0 or pokemon2.stats["hp"] <= 0:
            print(f"fim da partida. pokemon1 hp:{pokemon1.stats["hp"]}. Pokemon2 hp: {pokemon2.stats["hp"]}") #colocar quem morreu no print.
            return False
        else:
            return True

    def order_by_speed(p1, p2):
        return (p1, p2) if p1.stats['speed'] >= p2.stats['speed'] else (p2, p1)
    
    def attack(attacker, rival, move):
        move_power = moves[move]

        attack_power = 2 * attacker.level / 5 + 2 * move_power * attacker.stats['attack'] / rival.stats['defense'] / 50 + 2 #falta adicionar modificador

        rival.stats["hp"] -= attack_power
        print(attack_power)

    while True:
        print(f"pokemon1 hp:{pokemon1.stats["hp"]}. Pokemon2 hp: {pokemon2.stats["hp"]}")

        faster, slower = order_by_speed(pokemon1, pokemon2)

        movefaster = faster.select_attack()
        moveslower = slower.select_attack()

        attack(faster, slower, movefaster)
        if nobody_dies():
            attack(slower, faster, moveslower)
        else:
            print(f"fim da partida. pokemon1 hp:{pokemon1.stats["hp"]}. Pokemon2 hp: {pokemon2.stats["hp"]}")
            break

#def battle_wild()
#cental = BattleCentral()
    
game = Game()
game.start()

#battle(red, ash)
#update_stats(ash)
#update_stats(red)

#battle(ash, red)