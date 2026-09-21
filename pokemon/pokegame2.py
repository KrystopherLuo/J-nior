from battle import battle
from pokemoncentral import create_random_pk, create_pk #esses vão permancer, deixei até separado.

#from IA_controlers.randomNPC import IAGenericController
#from playercontroller import PlayerController

#from trainer import Trainer
from trainer import Player, Trainer
#from pokemon import Pokemon #isso era pra sumir ao longo que as classes vão ficando independentes tipo o player convoca os pokemon

import random
import csv

#talevz pra programar os moves e habilidades eu tenha que colocar pra cada um um parâmetro "posmove" "posstart" "posdead" que todos tenham mas nem todos usem
class Game:
    def __init__(self):
        self.gamerules = {

        }

    #def create_trainer(self, nick, controller): #starter
    #    if not nick in self.active_players:
    #        self.active_players[nick] = Trainer(nick, self.battlecentral, self.pokemoncentral, controller)

    #        #player.select_starter()

    #        return self.active_players[nick]

    def wild_battle(self, player):
        #input escola sua zona e blablabla, talvez o player devesse ficar aqui.
        
        battle(player, create_pk()) #createrandom deveria receber a zone

    def start(self): # o jogo tem que rodar aqui.

        player = Player("ash") #o jogo é pra ser singleplayer, sei nem porque adicionei coisa de duelo, mas vai servir pra fazer os npc de qualquer forma.

        venusaur = create_pk(1, 80, [31, 31, 31, 31, 31, 31], [0, 0, 0, 0, 0, 0], "hardy")
        charizard = create_pk(3, 80, [31, 31, 31, 31, 31, 31], [0, 0, 0, 0, 0, 0], "hardy")

        player.receive_pokemon(charizard)
        player.receive_pokemon(venusaur) 

        #npc = Trainer("gary", self.battlecentral, self.pokemoncentral) #era pra ter um playermanager pra cuidar disso.
        #npc.receive_pokemon(3, 80, [31, 31, 31, 31, 31, 31], [0, 0, 0, 0, 0, 0], "hardy")
        #npc.receive_pokemon(6, 80, [31, 31, 31, 31, 31, 31], [0, 0, 0, 0, 0, 0], "hardy")  

        commands = ["wild", "npcbattle"]
        commands_functions = {
            "wild" : self.wild_battle
        }

        self.wild_battle(player)

        while False:
            command = input("digite um comando: ")

            if command in commands:
                commands_functions[command]
            elif command == "quit": 
                break
            else:
                print("comando inválido")


        #while True:
        #    command = player.command

    #def artificial_create
    
game = Game()
game.start()