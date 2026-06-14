import glob
from operator import index, le


no_primes = set()
primes = [2]
primes_verificated = [2]

def add_prime(prime):
    global last_prime
    global primes
    global primes_verificated
    primes.append(prime)
    primes_verificated.append(1)
    last_prime = prime

last_prime = 2


for p in range(9):
    limit = last_prime * 2
    first_prime = last_prime
    print(f'first_prime: {first_prime}')
    print(f'limit: {limit}')

    for prime in primes:
        print(f'prime: {prime}')
        prime_idc = primes.index(prime)
        print(f'prime idc: {prime_idc}')

        print(f'primes verificated: {primes_verificated}')
        selected = prime * primes_verificated[prime_idc]
        print(f'selected: {selected}')
        while selected <= limit:
            no_primes.add(selected)
            print(f'no primes: {no_primes}')

            primes_verificated[prime_idc] += 1
            selected = prime * primes_verificated[prime_idc]

    #acessar os primos
    temp_primes = set(range(first_prime + 1, limit, +1)) - no_primes
    temp_primes_list = list(temp_primes)
    temp_primes_list.sort()

    for iten in temp_primes_list:
        add_prime(iten)
        print(f'primes: {primes}')


print(f'no primes: {no_primes}')
print(f'primes: {primes}')
print(f'verificated: {primes_verificated}')

#refazer verificando só o intervalo dos primos descobertos