import os
os.system("cls" if os.name == "nt" else "clear")

frutas = ["Banana", "Amora", "Morango", "Acerola", "Tangerina"]
frutas.append("Laranja")
frutas.pop(2)
frutas.sort()

print(*frutas, sep = ", ")