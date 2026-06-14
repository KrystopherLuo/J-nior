import random



class Cabelos:
    def __init__ (self, fragilidade):
        self.fragilidade = fragilidade
        self.tamanho = 0
        self.resultados = []
        self.cortes = 0
        self.media = 0

    def crescer_cabelo(self, repetições, modo): #No modo 1 'repetições' regula a quantidade de crescimento, no modo 2 regula os cortes.
        x = 0 #Isso aqui é variável local né? Porque eu criei ela dentro da função
        soma = 0

        while x < repetições:
            self.tamanho += 1
            num = random.random() #16 ou 17 casas, o deepssek não quis me dizer exatamente.
            if num <= self.fragilidade: #corte
                self.resultados.append(self.tamanho)
                self.cortes += 1
                self.tamanho = 0
                if modo == 2: #se modo = 2, x aumenta apenas a cada corte.
                    x += 1
            if modo == 1: #se modo = 1, x aumenta a cada crescimento, independente de ter sido cortado ou não.
                x += 1

        for itens in self.resultados:
            soma += itens
        self.media = soma / self.cortes
        #Também poderia trocar 'modo == 1 ou 2' por 'modo == "crescimento" ou "cortes" ' mas acho que prefiro com 1 e 2, depois é só eu converter. 


cabelo1 = Cabelos(0.05)
cabelo2 = Cabelos(0.02)

cabelo1.crescer_cabelo(4, 2)
cabelo2.crescer_cabelo(10, 2)

print(cabelo1.tamanho)
print(cabelo2.tamanho)

print(cabelo1.resultados)
print(cabelo2.resultados)

print(cabelo1.media)
print(cabelo2.media)