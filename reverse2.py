import random

class RobotFactory:
    def __init__(self):
        self.last_id = 0
        self.robots = {}
        self.robots_data = []
        #self.demand = 0

    def create(self, starting_capital, start_bet, duplicate):
        self.last_id += 1

        new_robot_name = f'robot{self.last_id}'
        print(f'iniciando robô {self.last_id}')
        self.robots[new_robot_name] = Robot(starting_capital)
        
        if start_bet:
            self.robots[new_robot_name].bet_until_die('black', 200, Martingale(), duplicate)
        return self.robots[new_robot_name]


class Robot:

    def __init__(self, starting_capital,):
        self.capital = starting_capital
        self.data = {
            'starting_capital' : starting_capital,
        }

    def bet_until_die(self, color, base_amount, _strategy, duplicate): 
        color_values = {
            'black' : 2,
            'white' : 2,
            'green' : 30
        }

        if color in color_values:
            print(f'========== Inicializando robô de nome {self} ==========')

            bet_amount = base_amount
            strategy = _strategy
            color_multiplier = color_values[color]
            bet_count = 0
            true_bet_amount = bet_amount * strategy.multiplier
            successful_bets = 0
            unsuccessful_bets = 0
            children = 0
            greatest_capital = self.capital
                
            while self.capital > true_bet_amount:
                
                bet_count += 1
                print(f'Iniciando aposta de número {bet_count}') #não sei traduzir essa frase.
                    
                print(self.capital)
                self.capital = self.capital - true_bet_amount
                print(self.capital)

                if roulette(color):
                    print(f'aposta bem sucedida, você ganhou {true_bet_amount}') #não funciona direito pra cores maiores que 2x.
                    successful_bets += 1
                    self.capital += true_bet_amount * color_multiplier
                    strategy.on_win()
                    if self.capital >= 4000 and duplicate:
                        #factory.demand += 1 #modificável
                        self.capital -= 2000
                        children += 1
                else:
                    print(f'aposta mal sucedida, você perdeu {true_bet_amount}')
                    unsuccessful_bets += 1
                    strategy.on_loss()
                            

                true_bet_amount = bet_amount * strategy.multiplier
                print(self.capital)
            print(f'apostas bem sucedidas: {successful_bets}')
            print(f'apostas mal sucedidas: {unsuccessful_bets}')

            self.data['final capital'] = self.capital
            self.data['seccessful bets'] = successful_bets
            self.data['unsuccessful bets'] = unsuccessful_bets
            self.data['children'] = children

            factory.robots_data.append(self.data)
        else:
            print('Values Error')

class Martingale:
    def __init__(self):
        self.multiplier = 1
    def on_win(self):
        self.multiplier = 1
    def on_loss(self):
        self.multiplier *= 2

def roulette(player_color):
    num = random.randint(1,37)

    if num <= 18:
        num_color = 'black'
    elif num <37:
        num_color = 'white'
    else:
        num_color = 'green'

    if num_color == player_color:
        r = True
    else:
        r =  False
    return r

factory = RobotFactory()

for i in range(100):
    robot1 = factory.create(2000, True, False)

    demand = 0
    for _ in factory.robots_data:
        demand += _['children']
    while demand >0:
        demand -= 1
        factory.create(2000, True, False)

    print(factory.robots)
    for i in factory.robots_data:
        print(i)

    with open ('resultados.txt', 'a') as file:
        file.write(f'{factory.robots_data}\n')

#ele tá executando o robô 2 no meio da função do robô 1. Vou tentar corrigir