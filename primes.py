import glob
from operator import index, le


no_primes_set = set()

primes = [2]
primes_verification = [1] #index desses 2 tem que ser igual pra o mesmo número
last_prime = 2
last_prime_idc = primes.index(last_prime)

unverified = []

def add_prime(prime, primes, primes_verification):
    global last_prime
    global last_prime_idc
    
    primes.append(prime)
    primes_verification.append(1)

    last_prime = prime
    last_prime_idc = primes.index(last_prime)

def move_number(list1, index, list2):
    list2.append(list1[index])
    list1.pop(index)

#você precisa saber todos os não primos antes do maior primo conhecido

#se tiver intervalo na fusão de no primes e primes: primes.append(invervalo)


for z in range(5):
    print(f'primes_verification[last_prime_idc]: {primes_verification[last_prime_idc]}')
    primes_verification[last_prime_idc] += 1
    print(f'primes_verification[last_prime_idc]: {primes_verification[last_prime_idc]}')
    limit = last_prime * primes_verification[last_prime_idc]
    no_primes_set.add(last_prime * primes_verification[last_prime_idc])
    print(f'limite = {limit}')

    for prime in primes:

        print(f'primo: {prime}')
        print(f'primes verification = {primes_verification}')
        print(f'index do primo em questão: {primes.index(prime)}')

        while prime * primes_verification[primes.index(prime)] <= limit:
            no_primes_set.add(prime * primes_verification[primes.index(prime)])

            primes_verification[primes.index(prime)] += 1 #ainda falta adicionar o last prime
            print(f'primes verification = {primes_verification}')
            print(f'primo: {prime}')
    
    primes_set = set(range(last_prime, limit, +1)) - no_primes_set #preciso primeiro ordenar pra depois usar o add prime
    temp_list = list(primes_set)
    temp_list.sort #lista crescente dos primos encontrados
    print(temp_list)
    for iten in temp_list:
        add_prime(iten, primes, primes_verification)

print(primes_set)
print(no_primes_set)
print(last_prime)
print(last_prime_idc)

#        if not prime == last_prime:
#           while prime * primes_verification[i] <= limit:
#                primes_verification[i] += 1

#    add_prime(new_prime)


#se pulou algum número, primo.
#parar no dobro do número que sobrou.
#você não precisa saber o max percorrendo toda a lista, mas só precisa saber o último número adicionado.
#tentar fazer com o mínimo de loop possível