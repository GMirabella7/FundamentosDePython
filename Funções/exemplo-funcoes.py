import os
os.system("cls" if os.name == "nt" else "clear")

# Definição da função
def saudacao() :
    print("Olá")

saudacao()

print("-----------------------")

# Crie uma função com o nome que você quiser, que printe qualquer coisa,
# logo em seguida você deverá chamar essa função

def gabriel() :
    print("Qualquer coisa")

gabriel()

print("-----------------------")

def imprimirNome(nome) :
    print(f"Nome informado: {nome}")

imprimirNome("Gabriel")

print("-----------------------")

def soma(x, y) :
    res = x + y
    print(f"O resultado da soma dos dois números é: {res}")

soma(5, 6)
soma(10, 10)

print("-----------------------")

def nomeCompleto(nome2, sobrenome) :
    print(f"Nome: {nome2}")
    print(f"Sobrenome: {sobrenome}")
    print(f"Nome completo: {nome2} {sobrenome}")

nomeCompleto("Gabriel", "Mirabella")

print("-----------------------")

def dobro(num) :
    print(f"O dobro de {num} é {num*2}")

dobro(43)

print()

print("-----------FUNÇÕES COM RETORNO------------")

def devolverLivro(livro) :
    return livro

devolucao = devolverLivro("O Peregrino")

print(f"Você tem que devolver o livro: {devolucao}")

print("-----------------------")

def triplo(n) :
    return n * 3

varTriplo = triplo(30)

print(f"O triplo é {varTriplo}")