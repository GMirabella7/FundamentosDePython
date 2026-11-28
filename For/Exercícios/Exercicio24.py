# Faça um programa que imprima na tela a tabuada de 1 a 10

for x in range(1, 11):
    print(f"A tabuada do {x} é:")
    for y in range(x, (x*10+1), x):
        print(y)
    print()