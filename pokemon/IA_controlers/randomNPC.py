import random

class IAmanager:
    def __init__(self):
        pass
    def create_ia(self,):
        pass

class IAGenericController:
    def __init__(self):
        pass
    def choice(self, pokemon):
        selected = random.choice(pokemon.moves)
        return selected
    def respond_request(self):
        return True

#IA cyntia = IAmanager.create(IAgeneric, função da cyntia)