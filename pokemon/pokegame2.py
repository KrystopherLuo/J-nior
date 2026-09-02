import platform

from battle import BattleCentral
from pokemoncentral import PokemonCentral #esses vão permancer, deixei até separado.

#from IA_controlers.randomNPC import IAGenericController
#from playercontroller import PlayerController

#from trainer import Trainer
from trainer import Player
from trainer import NPC
#from pokemon import Pokemon #isso era pra sumir ao longo que as classes vão ficando independentes tipo o player convoca os pokemon

import random
import csv

#preciso criar um sistema pra batalhas wild e captura de pokemon wild.
#adicionar um pop no selectable quando um pokemon morre.
#vou mudar toda a arquitetura do swap e do time pra transformar em uma lista.
#talevz pra programar os moves e habilidades eu tenha que colocar pra cada um um parâmetro "posmove" "posstart" "posdead" que todos tenham mas nem todos usem
#Tenho que polir esse script, na parte que tenho que especificar o pokemon no código da batalha, bem, não me parece muito eficiente.

class Game:
    def __init__(self):
        self.gamerules = {

        }

        self.battlecentral = BattleCentral()
        self.pokemoncentral = PokemonCentral()

    #def create_trainer(self, nick, controller): #starter
    #    if not nick in self.active_players:
    #        self.active_players[nick] = Trainer(nick, self.battlecentral, self.pokemoncentral, controller)

    #        #player.select_starter()

    #        return self.active_players[nick]

    def wild(self, player):
        #input escola sua zona e blablabla, talvez o player devesse ficar aqui.
        
        self.battlecentral.battle(player, self.pokemoncentral.create_random_pk()) #createrandom deveria receber a zone

    def start(self): # o jogo tem que rodar aqui.

        player = Player("ash", self.battlecentral, self.pokemoncentral) #o jogo é pra ser singleplayer, sei nem porque adicionei coisa de duelo, mas vai servir pra fazer os npc de qualquer forma.
        player.receive_pokemon(6, 80, [31, 31, 31, 31, 31, 31], [0, 0, 0, 0, 0, 0], "hardy") #esse sistema devia ficar em pokemoncentral.

        #npc = NPC("gary", self.battlecentral, self.pokemoncentral) #era pra ter um playermanager pra cuidar disso.
        #npc.receive_pokemon(3, 80, [31, 31, 31, 31, 31, 31], [0, 0, 0, 0, 0, 0], "hardy")
        #npc.receive_pokemon(6, 80, [31, 31, 31, 31, 31, 31], [0, 0, 0, 0, 0, 0], "hardy")  
        npc = self.pokemoncentral.create_random_pk()
        

        player.receive_pokemon(3, 80, [31, 31, 31, 31, 31, 31], [0, 0, 0, 0, 0, 0], "hardy")


        #player.battle_challenge(npc)
        self.battlecentral.battle(player, npc)

        commands = ["wild", "npcbattle"]
        commands_functions = {
            "wild" : self.wild
        }



        while True:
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