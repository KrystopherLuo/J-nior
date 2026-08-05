import random
import csv

from trash import pokemon

#Eu quero que os npc possam dar um request no player e que sejam tratados como trainers.
#preciso criar um sistema pra batalhas wild e captura de pokemon wild.
#preciso ajustar o bagulho da race, pqp.
#tá dando alguns erros porque a pokedex é global
#adicionar um pop no selectable quando um pokemon morre.
#vou mudar toda a arquitetura do swap e do time pra transformar em uma lista.
#talevz pra programar os moves e habilidades eu tenha que colocar pra cada um um parâmetro "posmove" "posstart" "posdead" que todos tenham mas nem todos usem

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
        self.team = []


        
        self.battle_central = battlecentral
        self.pokemon_central = pokemoncentral

        self.box = []

        self.npc_battle_requests = []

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

        self.team.append(pokemon)

        pkteamindex = len(self.team)

        self.team[pkteamindex-1].teamindex = pkteamindex

        print(self.team)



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
        self.battle_challenge(battlecentral.create_wild_battle) #colocar esse battlecentral como variável da classe do trainer

        #continuidade pro método de pc

class BattleCentral:
    def __init__(self):
        pass
    def battle(self, player1, player2):
        response = player2.battle_request(player1)
        if response:
            #o problema é que aqui ele cria uma cópia, e não se refere a esse item do player.


            print("=======Batalha aceita.=======")

            for player in (player1, player2):
                print()
                for pokemon in player.team:
                    print(f"pokemon raceid: {pokemon.raceid}, pokemon teamindex: {pokemon.teamindex}, pokemon stats: {pokemon.stats}.")

                

            while True:
                print("=====Início do turno=====")

                print(player1.team[0].stats["hp"])
                print(player2.team[0].stats["hp"])

                print(pokedex[player1.team[0].raceid])
                print(pokedex[player2.team[0].raceid])

                player1_move = player1.select_attack(player1.team[0])
                player2_move = player2.select_attack(player2.team[0]) #colocar script da batalha

                if player2.team[0].stats["speed"] > player1.team[0].stats["speed"]:
                    self.attack(player2.team[0], player1.team[0], player2_move)
                    print(player1.team[0].stats["hp"])

                    if self.deathprotocol(player1, player1.team[0], player2):
                        self.end_battle(player2)
                        break
                else:
                    self.attack(player1.team[0], player2.team[0], player1_move)
                    print(player2.team[0].stats["hp"])

                    if self.deathprotocol(player2, player2.team[0], player1):
                        self.end_battle(player1)
                        break

    def end_battle(self, winner):
        print(f"{winner.nick} ganhou a batalha")

    def deathprotocol(self, chekingplayer, chekingpokemon_slot, possiblewinner): #o death protocol funciona pra verificar se o pokemon em batalha morreu e, se sim, requisitar uma troca e encerrar a batalha se estiver todo mundo morto.
        if not chekingpokemon_slot.isalive(): #trocar player1 por verificado e atacante

            if chekingplayer.isalive()[0]:

                for pokemon in chekingplayer.team:
                    print(f"pokemon raceid: {chekingpokemon_slot.raceid}, pokemon teamindex: {'depois eu coloco'}, pokemon hp: {pokemon.stats["hp"]}")

                while True:
                    try:
                        choised = int(input("escolha o número de um pokemon no seu time pra ser trocado."))
                        break
                    except ValueError:
                        print("blablabla")

                while not chekingplayer.team[choised - 1].stats["hp"] > 0:
                    choised = input("escolha o número de um pokemon no seu time pra ser trocado.")

                chekingplayer.swap_pokemon(1, choised)

                return False #a partida não acabou
            else:
                self.end_battle(possiblewinner) #talvez depois seja melhor colocar a verificação de batalha acabada no while depois
                return True #a partida acabou
        else:
            return False #a partida não acabou
            

    def attack(self, attacker, rival, move): #não sei se o ideal é isso estar aqui ou no battlemanager.
        move_power = moves[move] #eu deveria mudar o nome desse dict pra "moves_powerS"
        
        attack_power = 2 * attacker.level / 5 + 2 * move_power * attacker.stats['attack'] / rival.stats['defense'] / 50 + 2 #falta adicionar modificador
        
        rival.stats["hp"] -= attack_power
        print(attack_power)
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

        self.level = level

        self.teamindex = 0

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
            "hp" : iv[0],
            "attack" : iv[1], 
            "defense" : iv[2],
            "spattack" : iv[3],
            "spdefense" : iv[4],
            "speed" : iv[5],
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