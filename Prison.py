import random

colors = ['red', 'blue']

class Prisioner:
    def __init__(self, position):
        self.color = random.choice(colors)
        self.position = position
        self.view_red = 0

    def guess(self):
        if not self.position == 1:
            pass
        else:
            for i in view:

class Queue:
    def __init__(self):
        self.queue = {

        }
    def create(self):
        for i in range(100):

            self.queue[f'prisioner {i}'] = Prisioner(i, random.choice(colors))

        for i in range(100, 1, -1):
            if self.queue[f'prisioner {i}'].color == 'red':
                red_prisioners = 'odd'
        #for name, value in self.queue.items():

