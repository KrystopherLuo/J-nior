número_de_usuários = 0
canal = 0

class ControleRemoto:
    def __init__(self, cor, altura, largura, profundidade):
        global número_de_usuários 
        número_de_usuários += 1

        self.cor = cor
        self.altura = altura
        self.largura = largura
        self.profundidade = profundidade

    def canal(self, número):
        global canal

        canal += número



controle1 = ControleRemoto('preto', '10cm', '5cm', '0,3cm')
print(controle1.cor)

controle2 = ControleRemoto('cinza', '10cm', '5cm', '0,3cm')
print(controle2.cor)

print(número_de_usuários)

controle1.canal(5)
print(canal)