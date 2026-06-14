import random

class Agent:
    def __init__(self):
        self.itens = { #melhor criar tudo vazio primeiro e depois adicionar os itens aleatórios
            'apple' : 0,
            'banana' : 0,
            'orange' : 0,
        }
        self.values = {
            'apple' : 1,
            'banana' : 1,
            'orange' : 1,
        }
    def edit_weights(self, applequant, bananaquant, orangequant, appleval, bananaval, orangeval):
        self.itens['apple'] = applequant
        self.itens['banana'] = bananaquant
        self.itens['orange'] = orangequant

        self.values['apple'] = appleval
        self.values['banana'] = bananaval 
        self.values['orange'] = orangeval

#itens = ['apple', 'banana', 'orange']

class Society:
    def __init__(self): 
        self.agents = []
    def create_agent(self, pars): #cria 1, o parâmetros booleano serve pra decidir o modo aleatório ou não ou talvez uma table
        if isinstance(pars, list): # pars = israndom, applequant, bananaquant, orangequant, appleval, bananaval, orangeval
            if isinstance(pars[0], bool):
                self.agents.append(Agent())
                agent = self.agents[len(self.agents)-1] #len -1

                if not pars[0]:
                    
                    weights_pars = pars[1:7]
                    _pass = True
                    for i in weights_pars:  #isso é só pra verificar se os itens do 1 ao 6 são inteiros.   
                        if not isinstance(i, float):
                            _pass = False
                    if _pass:
                        agent.edit_weights(*weights_pars)
                        

                if pars[0]:

                    weights = []
                    for i in range(3):
                        weights.append(random.randint(1, 10)) #quantidade aleatória
                    for i in range(3):
                        weights.append(random.randint(0, 20)/10) #valores aleatórios, depois testar com negativos 

                    print(*weights)
                    

                    agent.edit_weights(*weights)
    def negociate(self,):
        pass #pensar como vai funcionar a lógica do negociate
    #def negotiate(self): #o de cima tem que ser uma table.
    #    for i in itens:
    #        pass
society = Society()

weightstab = [True]

society.create_agent(weightstab)

#test_tab = [10, 10, 10, 10, 10, 10]
#society.agents[0].edit_weights(*test_tab) Não entendo o que difere testlab de weights, porque test funciona e weights não?
print(society.agents[0].itens)
print(society.agents[0].values)


class Panel:
    def __init__(self):
        pass
    def start(self):
        #commands = 
        while True:
            command = input("digite seu comando aqui: ")
            if command == "break":
                break
            else: 
                try:
                    exec(command) #temporário, depois eu faço tratamento.
                except TypeError as e:
                    print(f"Erro! O python disse: {e}")


#anotações de lógica:
#eu sei que o item mais valioso do agente, ele nunca vai trocar. (exceto se conseguisse trocar por varios de um item menos valioso e depois trocar de novo pelo item mais valioso com dois agentes difeerntes? Mas aqui os agentes são onicientes)

