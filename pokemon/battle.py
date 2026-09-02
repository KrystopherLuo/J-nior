from math import e
from random import choice
from pokemon import Pokemon

import random

from moves import moves

import pokemon
from trainer import Trainer

#colocar print pro jogador saber o que tá acontecendo na batalha tipo que movimento foi escolhido e tals

class BattleCentral:
    def __init__(self):
        self.inbattle = False

    def battle_obsoleto(self, player1, player2): #ou eu faço o battle suportar batalhas selvagens, ou eu crio uma função específica battle_wild.
        response = player2.battle_request()
        if response:

            if isinstance(player1, Trainer) and isinstance(player2, Trainer):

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

                if player1.get_firstpk().stats["speed"] >= player2.get_firstpk().stats["speed"]:
                    rankspeed = (player1.get_firstpk(), player2.get_firstpk(), player1, player2)
                else:
                    rankspeed = (player2.get_firstpk(), player1.get_firstpk(), player2, player1)

                for i in range(2):
                    self.attack(rankspeed[2], rankspeed[3])

                    if rankspeed[1].isalive():
                        rankspeed = (rankspeed[1], rankspeed[0], rankspeed[3], rankspeed[2])
                    else:
                        self.on_turn_end(rankspeed[3])
                        break #o ideal seria que o jogador e o npc selecionassem os moves antes de computar os ataque mas ok.

                    # if self.on_turn_end(rankspeed[0], rankspeed[1]):
                    #     self.end_battle(rankspeed[1])
                    #     whilebreak = True
                    #     break

    def battle(self, fighter1, fighter2): #preciso terminar esse reformulation battle
        

        print(f"{fighter1.nick} desafiou {fighter2.nick} para uma batalha.")
        endbattle = False
        assert isinstance(fighter1, Pokemon) or isinstance(fighter1, Trainer) and isinstance(fighter2, Pokemon) or isinstance(fighter2, Trainer), "erro, tentativa de iniciar batalhas com objetos que não podem batalhar"

        #depois eu dou del no fighteractindex só de raiva pro ter fudido com a legibilidade dessa parte do código. Talvez eu tire o loop for só por isso. Da pra usar continue também pra pular o que não é trainer e adicioanr tudo em uma lista.

        def orderspeed(pokemon1, pokemon2, pokemon1priority, pokemon2priority):
            assert isinstance(pokemon1priority, int) and isinstance(pokemon2priority, int), "erro, prioridade não é um inteiro"

            if pokemon1priority == pokemon2priority:
                if pokemon1.stats['speed'] > pokemon2.stats["speed"]:
                    return (pokemon1, pokemon2)
                elif pokemon1.stats['speed'] < pokemon2.stats["speed"]:
                    return(pokemon2, pokemon1)
                else:
                    return random.choice(((pokemon1, pokemon2), (pokemon2, pokemon1)),)
            else:
                if pokemon1priority > pokemon2priority:
                    return (pokemon1, pokemon2)
                elif pokemon1priority < pokemon2priority:
                    return (pokemon2, pokemon1)


        def define_priority(pokemon, turn_action):
            #definir o de moves
            if turn_action[0] == "attack":
                move_priority = 0 #depois eu mudo isso pra pegar a informação do move do pokemon.
                ability_priority = 0
                return move_priority + ability_priority
            actions_priority = {
                "attack" : 0,
                "run" : 6,
                "capture" : 6,
                "switch" : 6
            }
            return actions_priority[turn_action[0]]

        def execute_attack(trainer, rival, turn_action): #aqui não necessariamente é um trainer tirando no useitem
            self.attack(trainer.get_firstpk(), turn_action[1], rival.get_firstpk())

        def execute_run(trainer, rival, turn_action):
            num = random.random()
            if num <= 0.5:
                print(f"{trainer.nick} fugiu covardemente.")

                nonlocal endbattle
                endbattle = True

        def execute_item(trainer, rival, turn_action):
            if isinstance(rival, Pokemon) and rival.iswild: #se não for, aqui você perde turno.
                num = random.randint(1, 100)
                if num <= 50:
                    print(f"{trainer.nick} capturou com sucesso {rival.race_name}")

                    trainer.receive_pokemon(rival)

                    nonlocal endbattle
                    endbattle = True
                else:
                    print(f"A pokebola falhou.")

        def execute_switch(trainer, rival, turn_action):
            assert trainer.isalive()[1], "trainer não está vivo para trocar de pokemon"
            assert isinstance(trainer, Trainer)
            trainer.battle_swap_pokemon()

        actions = {
            "attack" : execute_attack,
            "run" : execute_run,
            "capture" : execute_item,
            "switch" : execute_switch
        }

        def execute_action(fighter, rival, fighter_turn_action): #execute tá sendo usada só pra pokemon mas capture precisa de um treinador.
            actions[fighter_turn_action[0]](fighter, rival, fighter_turn_action)

        while fighter1.able_to_battle() and fighter2.able_to_battle() and endbattle == False:
            print(f"Lutadores hp: {fighter1.nick} hp: {fighter1.get_firstpk().stats["hp"]}. {fighter2.nick} hp: {fighter2.get_firstpk().stats["hp"]}")

            #on_enter_battle(pokemon1, pokemon2)
            fighter1_action = fighter1.choice_turn_action()
            fighter2_action = fighter2.choice_turn_action()

            fighter1_priority = define_priority(fighter1.get_firstpk(), fighter1_action)#colocar coisa pra puxar a prioridade dos moves depois de fazer o reformulation moves
            fighter2_priority = define_priority(fighter2.get_firstpk(), fighter2_action) #PQPPPP .team[0] não 

            rank_speed = orderspeed(fighter1.get_firstpk(), fighter2.get_firstpk(), fighter1_priority, fighter2_priority)

            for pokemon in rank_speed:

                if pokemon == fighter1.get_firstpk(): #tá muito manual, pode ser trocado, mas agora não.
                    fighter_turn_action = fighter1_action
                    fighter = fighter1
                    fighter_rival = fighter2
                else:
                    fighter_turn_action = fighter2_action
                    fighter = fighter2
                    fighter_rival = fighter1

                if pokemon.isalive():
                    execute_action(pokemon, rank_speed[1], fighter_turn_action) #execute tá sendo usada só pra pokemon mas capture precisa de um treinador.

                self.on_turn_end(fighter_rival) #if o cara morreu, break. falta isso pra não o cara que morreu aproveitar o turno.

                rank_speed = (rank_speed[1], rank_speed[0])

            print(f"turno acabado")

        #se ele continuou foi pq alguém morreu
        print(f"Batalha encerrada. lutadores info: {fighter1.nick} hp: {fighter1.get_firstpk().stats["hp"]}. {fighter2.nick} hp: {fighter2.get_firstpk().stats["hp"]}")


        


    def end_battle(self, winner):
        print(f"{winner.nick} ganhou a batalha")

    def on_turn_end(self, chekingtrainer): #o death protocol recebe player. funciona pra verificar se o pokemon em batalha morreu e, se sim, requisitar uma troca e encerrar a batalha se estiver todo mundo morto.
        chekingpk = chekingtrainer.get_firstpk()
        if not chekingpk.isalive():
            if isinstance(chekingtrainer, Trainer) and chekingtrainer.able_to_battle():
                chekingtrainer.battle_swap_pokemon() #aqui necessariamente é um treinador
                print(f"{chekingtrainer.nick} trocou para {chekingtrainer.get_firstpk().race_name}")
            else: 
                print("on turn end determina que a batalha deve ser encerrada.")

        else:
            print(f"chekingtrainer's hp: {chekingpk.stats["hp"]}") #e se tiver vivo executa as skills.

    def attack(self, attackercharacter, move, rivalcharacter): #não sei se o ideal é isso estar aqui ou no battlemanager.
        attacker = attackercharacter.get_firstpk()
        rival = rivalcharacter.get_firstpk()

        assert attacker.able_to_battle(), "O pokemon que deveria atacar não está vivo."

        #move = attacker_trainer.choice_move(attacker_trainer.team[0]) #tirar esse choice daqui.
        move_power = moves[move] #eu deveria mudar o nome desse dict pra "moves_powerS"

        attack_power = int(2 * attacker.level / 5 + 2 * move_power * attacker.stats['attack'] / rival.stats['defense'] / 50 + 2) #falta adicionar modificador

        if attack_power > rival.stats["hp"]:
            print(f"{attacker.race_name} deu {rival.stats["hp"]} de dano em {rival.race_name}")
            rival.stats["hp"] = 0
        else:
            rival.stats["hp"] -= attack_power
            print(f"{attacker.race_name} deu {attack_power} de dano em {rival.race_name}")
                #if challenger.pokemon #como se referir ao pokemon que está na batalha?

            print(f"hp do rival depois do ataque: {rival.stats["hp"]}")

    def capture(trainer, wild_pokemon):
         
        if isinstance(wild_pokemon, Pokemon) and wild_pokemon.iswild:
            if random.randint(0, 100)/100 <= wild_pokemon.catch_rate: # antes do < eu coloco o script pra calcular catch rate
                print(f"sucesso, o jogador {trainer.nick} capturou com sucesso {wild_pokemon.nick}")
                trainer.receive_pokemon(wild_pokemon)
        else:
            print("Você não pode capturar um pokemon de um treinador.")