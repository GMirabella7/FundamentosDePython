# Faça um programa que imprima na tela a tabuada de um número qualquer escolhido pelo usuário
# Jeito 1 de fazer

tabuada = int(input("Digite um número: "))

print(f"A tabuada do {tabuada} é:")

for x in range(1, 11):
    num = tabuada * x
    print(num)
