# Faça um programa que imprima na tela a tabuada de 1 a 10

import os # Importando a biblioteca
os.system("cls" if os.name == "nt" else "clear") # Adiciona clear antes de iniciar o código (para limpar o terminal)

for x in range(1, 11):
    print(f"A tabuada do {x} é:")
    for y in range(x, (x*10+1), x):
        print(y)
    print()