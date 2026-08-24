from math import e
from random import choice

from moves import moves

#colocar print pro jogador saber o que tá acontecendo na batalha tipo que movimento foi escolhido e tals

class BattleCentral:
    def __init__(self):
        self.inbattle = False
    def battle(self, player1, player2):
        response = player2.battle_request()
        if response:


            print("=======Batalha aceita.=======")

            self.inbattle = True
            for player in (player1, player2):
                print()
                for pokemon in player.team:
                    print(f"pokemon raceid: {pokemon.raceid}, pokemon teamindex: {pokemon.teamindex}, pokemon stats: {pokemon.stats}.")



            while self.inbattle:

                print("=====Início do turno=====")

                print(f"pokemon do {player1.nick}: {player1.team[0].race_name}, pokemon hp: {player1.team[0].stats["hp"]}")
                print(f"pokemon do {player2.nick}: {player2.team[0].race_name}, pokemon hp: {player2.team[0].stats["hp"]}")

                if player1.isalive()[0]: #essa arquitetura do death protocol não tá dando certo. 
                    if player2.isalive()[0]:

                        #o problema é claramente que o deathprotocol tá cuidando de muita coisa que poderia facilmente ser responsabilidade de um simples .isalive[0] aqui mesmo nessa função.
                        if player1.team[0].stats["speed"] >= player2.team[0].stats["speed"]:
                            self.attack(player1, player2)
                            self.deathprotocol(player2)
                        else:
                            self.attack(player2, player1)
                            self.deathprotocol(player1)

                        
                    else:
                        print(f"batalha encerrada. Jogador vitorioso: {player1.nick}")
                else:
                    print(f"batalha encerrada. Jogador vitorioso: {player2.nick}")

                    # if self.deathprotocol(rankspeed[0], rankspeed[1]):
                    #     self.end_battle(rankspeed[1])
                    #     whilebreak = True
                    #     break


    def end_battle(self, winner):
        print(f"{winner.nick} ganhou a batalha")

    def deathprotocol(self, chekingtrainer): #o death protocol funciona pra verificar se o pokemon em batalha morreu e, se sim, requisitar uma troca e encerrar a batalha se estiver todo mundo morto.
        if not chekingtrainer.team[0].isalive(): #trocar player1 por verificado e atacante

            if chekingtrainer.isalive()[0]:

                for pokemon in chekingtrainer.team:
                    print(f"pokemon raceid: {chekingtrainer.team[0].raceid}, pokemon teamindex: {'depois eu coloco'}, pokemon hp: {pokemon.stats["hp"]}")

                chekingtrainer.swap_pokemon(1, chekingtrainer.choice_alive_pokemon())

                print(f"{chekingtrainer.nick} trocou de pokemon para o {chekingtrainer.team[0].race_name}")

                self.inbattle = True #a partida não acabou
            else:
                #self.end_battle(possiblewinner) #talvez depois seja melhor colocar a verificação de batalha acabada no while depois #da pra tirar completamente esse endbattle fácil
                self.inbattle = False #a partida acabou
        else:
            self.inbattle = True #a partida não acabou


    def attack(self, attacker_trainer, rival_trainer): #não sei se o ideal é isso estar aqui ou no battlemanager.
        move = attacker_trainer.choice_move(attacker_trainer.team[0])
        move_power = moves[move] #eu deveria mudar o nome desse dict pra "moves_powerS"

        attacker = attacker_trainer.team[0]
        rival = rival_trainer.team[0]

        attack_power = int(2 * attacker.level / 5 + 2 * move_power * attacker.stats['attack'] / rival.stats['defense'] / 50 + 2) #falta adicionar modificador

        if attack_power > rival.stats["hp"]:
            print(f"{attacker.race_name} deu {rival.stats["hp"]} de dano em {rival.race_name}")
            rival_trainer.team[0].stats["hp"] = 0
        else:
            rival_trainer.team[0].stats["hp"] -= attack_power
            print(f"{attacker.race_name} deu {attack_power} de dano em {rival.race_name}")
            #if challenger.pokemon #como se referir ao pokemon que está na batalha?