#print('\33[0;30;41m ameixa \033[m')
from tkinter.font import ROMAN


def move_number(list1, index, list2):
    list2.append(list1[index])
    list1.pop(index)

list1 = [10, 20, 30, 40]
list2 = [10, 20, 30]

move_number(list1, 3, list2)

print(list1, list2)

meu_set = set()

meu_set.add(30)
meu_set.add(20)
meu_set.add(10)

print(meu_set)

meu_set2 = {20, 30}

print(meu_set - meu_set2)
print(meu_set2 - meu_set)

minha_table = list(meu_set)
print(minha_table)


primes_set = {5, 7}
max_prime = 0
for iten in list(primes_set).sort:
    if iten > max_prime:
        max_prime = iten

print(max_prime)

temp_primes = {3, 5, 7}
temp_primes = list(temp_primes)
print(temp_primes)
