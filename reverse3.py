import random

class Robot:
    def __init__(self):
        self.money = 2000
        self.sequence = 0
    def bet_until_die(self):
        pass

class Roulete:
    def __init__(self, colors, odds, rewards):
        self.colors = colors
        self.odds = odds
        self.rewards = rewards

class Rouletefac:
    def __init__(self):
        self.rouletes = []
    def create_roulete(self, colors, odds, rewards):
        if isinstance(colors, list) and isinstance(odds, list) and isinstance(rewards, list):
            if len(colors) == len(odds) == len(rewards) and not len(colors) == 0:
                