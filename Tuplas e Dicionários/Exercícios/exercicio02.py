# Crie um dicionário de um produto (nome, preço, estoque). Aumente o preço em 10% e adicione a chave "categoria"

import os
os.system("cls" if os.name == "nt" else "clear")

produto = {"nome": "Camiseta", "preço": 50, "estoque": 100}

produto["preço"] = round(((produto["preço"] / 100) * 10) + produto["preço"])
produto["categoria"] = "Roupas"

print(produto)