# Crie uma tupla com as coordenadas (latitude, longitude) de uma cidade, desempacote em duas variáveis e mostre cada uma.

import os
os.system("cls" if os.name == "nt" else "clear")

coordenadas = (-23.5062, -47.4559)
latitude, longitude = coordenadas

print("SOROCABA")
print(f"Latitude: {latitude}")
print(f"Longitude: {longitude}")