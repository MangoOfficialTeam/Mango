"""Herramientas básicas para los experimentos de eficiencia."""

import random
import sys
import time

# Permite ejecutar el archivo desde la raíz del proyecto.
sys.path.insert(0, sys.path[0] + "/..")
from cancion import Cancion
from algoritmos import busqueda_secuencial
from catalogo import buscar_cancion

TAMANOS = (500, 1000, 2000, 4000, 8000)
SEMILLA = 42


def generar_canciones(cantidad, semilla=SEMILLA):
    """Genera canciones reproducibles con identificadores únicos."""
    generador = random.Random(semilla)
    canciones = []
    for i in range(cantidad):
        canciones.append(Cancion(
            f"C{i:06d}", f"Canción {i}",
            f"Artista {generador.randint(1, 100)}",
            generador.randint(60, 360),
        ))
    return canciones


def medir(funcion, repeticiones):
    """Devuelve el tiempo medio de ejecución en segundos."""
    if repeticiones < 1:
        raise ValueError("El número de repeticiones debe ser positivo")
    inicio = time.perf_counter()
    for _ in range(repeticiones):
        funcion()
    return (time.perf_counter() - inicio) / repeticiones


def lote_busquedas(funcion, catalogo, cantidad_busquedas=1000):
    """Busca 500 identificadores existentes y 500 inexistentes."""
    generador = random.Random(SEMILLA)
    for i in range(cantidad_busquedas):
        if i % 2 == 0:
            identificador = f"C{generador.randrange(len(catalogo)):06d}"
        else:
            identificador = f"X{i:06d}"
        funcion(catalogo, identificador)


def main():
    print("Búsquedas en el catálogo (media por búsqueda en microsegundos)")
    print(f"{'Canciones':>10} {'Secuencial':>14} {'Binaria':>14}")
    for cantidad in TAMANOS:
        catalogo = generar_canciones(cantidad)
        secuencial = medir(lambda: lote_busquedas(busqueda_secuencial, catalogo), 3)
        binaria = medir(lambda: lote_busquedas(buscar_cancion, catalogo), 3)
        print(f"{cantidad:>10} {secuencial * 1000:>14.3f} {binaria * 1000:>14.3f}")


if __name__ == "__main__":
    main()
