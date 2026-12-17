"""Herramientas básicas para los experimentos de eficiencia."""

import random
import sys
import time

# Permite ejecutar el archivo desde la raíz del proyecto.
sys.path.insert(0, sys.path[0] + "/..")
from cancion import Cancion
from algoritmos import busqueda_secuencial, ordenar_insercion, mergesort
from catalogo import buscar_cancion
from estructuras import ListaDoble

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


def generar_ids_busqueda(cantidad_catalogo, cantidad_busquedas=1000):
    """Prepara búsquedas reproducibles, alternando aciertos y fallos."""
    if cantidad_catalogo <= 0:
        raise ValueError("El catálogo debe contener canciones")
    generador = random.Random(SEMILLA)
    return tuple(
        f"C{generador.randrange(cantidad_catalogo):06d}" if i % 2 == 0
        else f"X{i:06d}"
        for i in range(cantidad_busquedas)
    )


def lote_busquedas(funcion, catalogo, identificadores):
    """Ejecuta el mismo lote de identificadores para cada algoritmo."""
    for identificador in identificadores:
        funcion(catalogo, identificador)


def crear_lista(catalogo, orden):
    """Construye una lista enlazada antes de iniciar el cronómetro."""
    canciones = catalogo[:]
    if orden == "aleatorio":
        random.Random(SEMILLA).shuffle(canciones)
    lista = ListaDoble()
    if orden == "inverso":
        for i in range(len(canciones) - 1, -1, -1):
            lista.insertar_final(canciones[i])
    else:
        for cancion in canciones:
            lista.insertar_final(cancion)
    return lista


def medir_ordenacion(catalogo, orden, algoritmo, repeticiones=3):
    total = 0.0
    for _ in range(repeticiones):
        lista = crear_lista(catalogo, orden)
        inicio = time.perf_counter()
        algoritmo(lista, clave=lambda cancion: cancion.id)
        total += time.perf_counter() - inicio
    return total / repeticiones


def experimento_ordenacion():
    print("\nOrdenación de la lista enlazada (segundos)")
    print(f"{'Canciones':>10} {'Orden':>10} {'Inserción':>12} {'Mergesort':>12}")
    for cantidad in TAMANOS:
        catalogo = generar_canciones(cantidad)
        for orden in ("aleatorio", "ordenado", "inverso"):
            insercion = medir_ordenacion(catalogo, orden, ordenar_insercion)
            mezcla = medir_ordenacion(catalogo, orden, mergesort)
            print(f"{cantidad:>10} {orden:>10} {insercion:>12.6f} {mezcla:>12.6f}")


def experimento_duracion():
    print("\nDuración total iterativa y recursiva (microsegundos)")
    print(f"{'Canciones':>10} {'Iterativa':>12} {'Recursiva':>12}")
    fallo = False
    for cantidad in TAMANOS:
        lista = crear_lista(generar_canciones(cantidad), "ordenado")
        iterativa = medir(lista.duracion_total, 10) * 1000000
        try:
            recursiva = medir(lista.duracion_total_rec, 10) * 1000000
            resultado = f"{recursiva:.3f}"
        except RecursionError:
            resultado = "RecursionError"
            if not fallo:
                print(f"Primer fallo observado con {cantidad} canciones (límite {sys.getrecursionlimit()}).")
                fallo = True
        print(f"{cantidad:>10} {iterativa:>12.3f} {resultado:>14}")


def main():
    print("Búsquedas en el catálogo (media por búsqueda en microsegundos)")
    print(f"{'Canciones':>10} {'Secuencial':>14} {'Binaria':>14}")
    for cantidad in TAMANOS:
        catalogo = generar_canciones(cantidad)
        identificadores = generar_ids_busqueda(cantidad)
        secuencial = medir(lambda: lote_busquedas(busqueda_secuencial, catalogo, identificadores), 3)
        binaria = medir(lambda: lote_busquedas(buscar_cancion, catalogo, identificadores), 3)
        print(f"{cantidad:>10} {secuencial * 1000:>14.3f} {binaria * 1000:>14.3f}")


if __name__ == "__main__":
    main()
    experimento_ordenacion()
    experimento_duracion()
