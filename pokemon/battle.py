from moves import moves

#colocar print pro jogador saber o que tá acontecendo na batalha tipo que movimento foi escolhido e tals

class BattleCentral:
    def __init__(self):
        pass
    def battle(self, player1, player2):
        response = player2.battle_request()
        if response:


            print("=======Batalha aceita.=======")

            for player in (player1, player2):
                print()
                for pokemon in player.team:
                    print(f"pokemon raceid: {pokemon.raceid}, pokemon teamindex: {pokemon.teamindex}, pokemon stats: {pokemon.stats}.")

                

            while True:
                print("=====Início do turno=====")

                print(player1.team[0].stats["hp"])
                print(player2.team[0].stats["hp"])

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
                    while True:
                        try:
                            choised = int(input("escolha o número de um pokemon no seu time pra ser trocado."))
                            break
                        except ValueError:
                            print("blablabla")
                    if chekingplayer.team[choised - 1].stats["hp"] > 0:
                        break
                    else:
                        print("Selecione um pokemon não nocauteado.")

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