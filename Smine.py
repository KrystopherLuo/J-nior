import random
#import json

#class Game:
#    def __init__(self):
#        pass
#    def run(self):
#        pass

#   falta descapar o nome de um genérico pra algo que o player escolhe.
class Player:
    def __init__(self):
        self.player_name = 'Max'
        self.capital = 0
        self.ores_inventory = {
            'copper' : 0,
            'iron' : 0,
            'gold' : 0,
            'diamond' : 0,
        }
    def mine(self, mine):
        ore_found = minefactory.mines[mine].mine()
        self.ores_inventory[ore_found] += 1
    #def add_item(self, item):
       
class MineFactory:
    def __init__(self):
        self.mines = {
    
        }
        self.last_id = 0
    def create(self, _ores, _odds):
            
            self.last_id += 1
            new_name = 'mine' + str(self.last_id)
            self.mines[new_name] = Mine(_ores, _odds)
            return self.mines[new_name]
        
minefactory = MineFactory() #Já defini e já criei.

class Mine:
    def __init__(self, ores, odds):  #ores precisa ser uma table com a mesma quantidade de elementos que odds e a ordem igual
        self.ores = ores
        self.odds = odds #a some de todos tem que ser 100
    def mine(self):
        num = random.randint(1, 100)
        _sum = 0
        idc = 0 #índice
        #ore = 'nothing'
        for i in self.odds:
            _sum += i
            if num <= _sum:
                ore = self.ores[idc]
                break
                
            idc += 1
        return ore

class game:
    def __init__(self):
        self.player = Player()

    def run(self):
        while True:
            command = input('comand bar: ')
            
            
            if command in commands:
                commands[command](self.player)
            elif command == 'break':
                break
            else:
                print('Este comando não existe. Digite um comando válido ou help para uma lista de comandos válidos')

# ========== Aqui onde se cria novos minérios ==========
ores = {
    'copper' : { 'price' : 10, 'rarity' : 'common'},
    'iron' : { 'price' : 30, 'rarity' : 'rare'},
    'gold' : { 'price' : 100, 'rarity' : 'epic'},
    'diamond' : { 'price' : 300, 'rarity' : 'legendary'},
}       
        
#========== Aqui onde se cria novas minas ==========
minesconfig = [
    {
        'ores' : ['copper', 'iron', 'gold'],
        'odds' : [50, 40, 10],
    },
    {
        'ores' : ['copper', 'iron', 'gold', 'diamond'],
        'odds' : [20, 30, 40, 10],
    }
    ]
for i in minesconfig:
    if sum(i['odds']) == 100 and len(i['odds']) == len(i['ores']):  #soma de itens igual dos 2
        minefactory.create(i["ores"], i["odds"])
    else: 

        raise Exception(f'admin error! Soma dos odds de alguma mina difere de 100 ou a quantidade de itens difere.') #Como fazer pra o script parar aqui? Acho que tenho que emitir um erro.

#mine1 = minefactory.create(minesconfig['floresta']) #tenho que criar alguma coisa pra validar as entradas

#if minefactory.mines.get('mine1'):
#   print(mine1.mine())
    
#========== Aqui onde se cria novos comandos ==========
def _mine(player):
    selected_mine = 'mine' + str(input('digite qual mina pretende minerar: '))
    if selected_mine in minefactory.mines:
        player.mine(selected_mine) 
    else:
        print(f'Mina de nome {selected_mine} não existe.')

def _help(player):
    print(f'aqui está uma lista de comandos válidos, {player}')
    print(commands)
def _inventory(player):
    print(player.ores_inventory)
def _sell_all(player):
    for i, v in player.ores_inventory.items():
        player.capital += v * ores[i]['price']
        player.ores_inventory[i] = 0
def _capital(player):
    print(player.capital)
    
commands = {
    'mine' : _mine,
    'help' : _help,
    'inventory' : _inventory,
    'sell all' : _sell_all,
    'capital' : _capital,
    }
        
game1 = game()
game1.run()