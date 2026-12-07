import numpy as np
import matplotlib.pyplot as plt
import csv
import os

carpeta = os.path.dirname(os.path.abspath(__file__))

archivo = os.path.join(carpeta, "equiposChampions.csv")

# Leer los nombres y paises de los equipos
equipos = np.genfromtxt(archivo, delimiter=",", skip_header=1,
                        usecols=(0, 1), dtype=str, encoding="utf-8")

# Leer los datos numericos de cada equipo
datos = np.genfromtxt(archivo, delimiter=",", skip_header=1,
                      usecols=(2, 3, 4, 5, 6), dtype=int, encoding="utf-8")
datos = np.atleast_2d(datos)
equipos = np.atleast_2d(equipos)

ganados = datos[:, 0]
empatados = datos[:, 1]
goles_favor = datos[:, 3]
goles_contra = datos[:, 4]

puntos = ganados * 3 + empatados
diferencia_goles = goles_favor - goles_contra

# Organizar la tabla por puntos y diferencia de goles
orden = np.lexsort((-diferencia_goles, -puntos))

archivo_salida = os.path.join(carpeta, "tabla_posiciones.csv")

with open(archivo_salida, "w", newline="", encoding="utf-8") as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow(["equipo", "pais", "puntos", "diferencia_goles"])

    for i in orden:
        escritor.writerow([equipos[i, 0], equipos[i, 1],
                           int(puntos[i]), int(diferencia_goles[i])])

# Crear la grafica de barras
plt.figure(figsize=(12, 6))
plt.bar(equipos[orden, 0], puntos[orden])
plt.title("Puntos obtenidos por los equipos")
plt.xlabel("Equipos")
plt.ylabel("Puntos")
plt.xticks(rotation=60, ha="right")
plt.tight_layout()

plt.savefig(os.path.join(carpeta, "grafica_champions.png"))
plt.show()
