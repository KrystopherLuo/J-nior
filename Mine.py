import random

inventario = {
"pedra": 0,
"carvão": 0,
"ferro": 0,
"prata": 0,
"ouro": 0
}

bolsa = {

}

player = {
    "picareta" : 1
}

loja_de_minerios = {
    "pedra": 50, 
    "carvão": 80, 
    "ferro": 100, 
    "prata": 200, 
    "ouro": 300 
}

carteira = 0

def guardar_na_bolsa(item):
    inventario[item] = inventario[item] + 1
    print(inventario)

while True:

    try:
        comando = str(input('digite seu comando, help para uma lista de comandos válidos ou break para parar: '))

        mina = ["pedra", "carvão", "ferro", "prata", "ouro"] 
        pesos = [40, 30, 20, 7, 3] 

        if comando == "minerar":

            minerado = random.choices(mina, weights=pesos, k=1)[0]
            print(minerado)
            guardar_na_bolsa(minerado)


        if comando == "vender todos os minérios":
            for itens in inventario:
                carteira = carteira + inventario[itens] * loja_de_minerios[itens]
                print(carteira)


        if comando == "help":
            print()
            print("minerar: minera um minério aleatório e o deposita em seu inventário")
            print("inventario: mostra quais minérios ou pedras preciosas estão armazenadas em seu inventário")
            print("vender inventário: vende todas as pedras de seu inventário em troca de dinheiro na sua carteira")
            print("carteira: mostra quanto dinheiro você possui")
            print("break: encerra o programa")
            print()
            
        if comando == "break":
            break

        print ()
        print("================================")
        print("Nome: Herói da picareta")
        print(f"Sua picareta: {"picareta"}")

    except ValueError:
        print("Erro, por favor digite um valor válido.")