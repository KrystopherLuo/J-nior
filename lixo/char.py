class char:
    def __init__(self, damage, spa, range, critchance, critdamage):

        self.stats = {
            'damage' : damage,
            'spa' : spa,
            'range' : range,
            'critchance' : critchance,
            'critdamage' : critdamage,
        }

        self.multipliers = {
            'damage' : 1,
            'spa' : 1,
            'range' : 1,
            'critchance' : 0,
            'critdamage' : 1
        }

        self.trait = 'none'

traits = {
    'overload' : {
        'damage' : 3,
        'spa' : -0.05,
        'range' : 0,
        'critchance' : 0,
        'critdamage' : critdamage,
    }
}

class calculator:
    def __init__(self):
        pass
    def run(self):
        pass
    