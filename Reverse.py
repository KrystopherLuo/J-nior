#objetivo desse script é eplorar a estratégia de martighnele enquanto aprendo um pouco mais sobre dictiony's.

#Robô jogador do paradoxo de san petersburgo reverso
import random

lista_robôs = []

#robôzinho info
aposta_base = 200

R_id = 1 #robô id
R_quantidade = 50 #quantos robôs você quer executar
R_bem_sucedidos = 0
lucro_geral = 0
objetivo = 4000

valor_inicial_da_carteira = 2000

while R_id <= R_quantidade: #novo robô

    
    print(f'----- iniciando execução do robô número {R_id} -----')

    #informações básicas dos robôs
    #nota: se considerarmos que este jogo é baseado nas roletas vermelhas e pretas dos cassinos, o robô aposta sempre na cor preta.
    carteira = valor_inicial_da_carteira
    lucro = 0
    vez_da_aposta = 0
    Apostas_sucessos = 0
    multiplicador = 1
    maior_perda = 0
    maior_ganho = 0
    R_sucesso = False

    aposta_real = aposta_base * multiplicador #não sei se definir uma variável funcionaria nesse caso, acho que teria que ficar redefinindo toda hora mas vou tentar

    while aposta_real <= carteira: #nova aposta
        vez_da_aposta = vez_da_aposta + 1
        print()
        print (f"-----Aposta número {vez_da_aposta}-----")
        carteira = carteira - aposta_real

        #número aleatório  
        num = random.randint(1, 37) 
        print(f'número gerado: {num}')
        print()

        if num <= 18:
            ganho = aposta_real * 2
            carteira = carteira + ganho
            Apostas_sucessos = Apostas_sucessos + 1

            if ganho > maior_ganho:
                maior_ganho = ganho

            multiplicador = 1
            aposta_real = aposta_base * multiplicador

            print(f'aposta bem sucedida, você ganhou {ganho} com um multiplicador de {multiplicador}')
            print(f"você tem agora {carteira} na carteira")

        else: 
            print (f"aposta errada, você perdeu {aposta_real}")

            if aposta_real > maior_perda:
                maior_perda = aposta_real

            multiplicador = multiplicador * 2
            aposta_real = aposta_base * multiplicador

        print(f"você tem agora {carteira} na carteira")

        #if carteira >= objetivo:
        #    print(f'robô número {R_id} obteve sucesso em seu objetivo de dobrar a aposta inicial')
        #    R_sucesso = True
        #    R_bem_sucedidos = R_bem_sucedidos + 1

        #    break


        #fim das apostas

    print()
    print(f"---Relatório robô {R_id}---") #número do robô
    print(f'quantidade de apostas: {vez_da_aposta}') #apostas feitas
    print(f'quantidade de robôs bem sucedidos até agora: {R_bem_sucedidos}') #lembrar de corrigir o *até agora*, o script tá printando isso no fim de cada robô.
    print(f"Robôs que falharam: {R_quantidade - R_bem_sucedidos}")

    lucro = carteira - valor_inicial_da_carteira
    lucro_geral = lucro_geral + lucro
    
    novo_robô = {
    'robô_id' : R_id,
    'bem sucedido?' : R_sucesso,
    'apostas feitas' : vez_da_aposta,
    'vitórias em aposta' : Apostas_sucessos,
    'derrotas em aposta' : vez_da_aposta - Apostas_sucessos,
    'saldo_inicial' : valor_inicial_da_carteira,
    'saldo_final' : carteira,
    'lucro' : lucro,
    'maior ganho' : maior_ganho,
    'maior perda' : maior_perda
    }

    print (novo_robô)

    lista_robôs.append(novo_robô)

    R_id = R_id + 1

    #fim de cada robô
    
print('===============================================================================================================================================================')
for itens in lista_robôs:
    print(itens)
print(lucro_geral)
print('===============================================================================================================================================================')