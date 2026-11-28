# Faça um programa que imprima na tela a tabuada de um número qualquer escolhido pelo usuário
# Jeito 2 de fazer

tabuada = int(input("Digite um número: "))

print(f"A tabuada do {tabuada} é:")

for x in range(tabuada, (tabuada*10+1), tabuada):
    print(x)