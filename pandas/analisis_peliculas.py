import pandas as pd
import matplotlib.pyplot as plt

peliculas = pd.read_csv("peliculas.csv")

datos = peliculas[["titulo", "genero", "calificacion"]].copy()

datos["clásica"] = peliculas["anio"] < 1995

def clasificar(calificacion):
    if calificacion > 8.5:
        return "Excelente"
    elif calificacion >= 7.0:
        return "Buena"
    elif calificacion >= 5.0:
        return "Regular"
    elif calificacion >= 3.0:
        return "Mala"
    else:
        return "Pésima"

datos["Apreciación"] = datos["calificacion"].apply(clasificar)

datos.to_csv("peliculasProcesadas.csv", index=False)

promedios = peliculas.groupby("genero")["calificacion"].mean()

plt.figure(figsize=(10, 6))
promedios.plot(kind="bar")

plt.title("Promedio de calificación por género")
plt.xlabel("Género")
plt.ylabel("Promedio de calificación")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("generosCalificaciones.png")
plt.show()

cantidades = peliculas["genero"].value_counts()

plt.figure(figsize=(10, 6))
cantidades.plot(kind="bar")

plt.title("Cantidad de películas por género")
plt.xlabel("Género")
plt.ylabel("Cantidad de películas")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("generosCantidad.png")
plt.show()

print("Archivos generados correctamente.")