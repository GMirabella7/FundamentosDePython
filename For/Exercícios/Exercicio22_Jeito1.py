# Faça um programa que imprima os números ímpares de 0 a 50
# Jeito 1 de fazer

total = 0

for x in range(1, 51):
    if (total % 2) != 0 :
        print(total)
        total = total + 1