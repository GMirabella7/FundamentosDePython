# Dada a lista [3, 8, 1, 9, 4, 7], crie uma nova lista só com os números maiores que 5 (dica: use for e if)

import os
os.system("cls" if os.name == "nt" else "clear")

lista = [3, 8, 1, 9, 4, 7]

print(*lista, sep = ", ")

for x in lista :
    if x < 5 :
        lista.remove(x)

lista.sort()
print(*lista, sep = ", ")