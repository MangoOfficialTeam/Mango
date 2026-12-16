"""Genera las gráficas de los experimentos en eficiencia/graficas/."""

import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from experimentos import (TAMANOS, generar_canciones, generar_ids_busqueda, lote_busquedas, medir,
                          busqueda_secuencial, buscar_cancion, medir_ordenacion,
                          ordenar_insercion, mergesort, crear_lista)

DESTINO = __file__.replace('\\', '/').rsplit('/', 1)[0] + '/graficas/'


def guardar(nombre, titulo, ylabel):
    plt.title(titulo)
    plt.xlabel('Número de canciones')
    plt.ylabel(ylabel)
    plt.legend()
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig(DESTINO + nombre, dpi=150)
    plt.close()


def main():
    secuencial, binaria = [], []
    ordenaciones = {orden: ([], []) for orden in ('aleatorio', 'ordenado', 'inverso')}
    iterativa, recursiva = [], []
    for n in TAMANOS:
        catalogo = generar_canciones(n)
        identificadores = generar_ids_busqueda(n)
        secuencial.append(medir(lambda: lote_busquedas(busqueda_secuencial, catalogo, identificadores), 3) * 1000)
        binaria.append(medir(lambda: lote_busquedas(buscar_cancion, catalogo, identificadores), 3) * 1000)
        for orden, (insercion, mezcla) in ordenaciones.items():
            insercion.append(medir_ordenacion(catalogo, orden, ordenar_insercion))
            mezcla.append(medir_ordenacion(catalogo, orden, mergesort))
        lista = crear_lista(catalogo, 'ordenado')
        iterativa.append(medir(lista.duracion_total, 10) * 1000000)
        try:
            recursiva.append(medir(lista.duracion_total_rec, 10) * 1000000)
        except RecursionError:
            recursiva.append(float('nan'))
    plt.plot(TAMANOS, secuencial, marker='o', label='Secuencial')
    plt.plot(TAMANOS, binaria, marker='o', label='Binaria')
    guardar('busquedas.png', 'Búsquedas en el catálogo', 'Microsegundos por búsqueda')
    for orden, (insercion, mezcla) in ordenaciones.items():
        plt.plot(TAMANOS, insercion, marker='o', label=f'Inserción, {orden}')
        plt.plot(TAMANOS, mezcla, marker='o', linestyle='--', label=f'Mergesort, {orden}')
    guardar('ordenaciones.png', 'Ordenación de la lista enlazada', 'Segundos')
    plt.plot(TAMANOS, iterativa, marker='o', label='Iterativa')
    plt.plot(TAMANOS, recursiva, marker='o', label='Recursiva (hasta el límite)')
    plt.text(0.02, 0.96, 'Sin punto: límite de recursión alcanzado',
             transform=plt.gca().transAxes, va='top', fontsize=8)
    guardar('duracion.png', 'Suma de duraciones', 'Microsegundos')
    print(f'Gráficas guardadas en {DESTINO}')


if __name__ == '__main__':
    main()
