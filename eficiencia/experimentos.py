"""
Experimentos de eficiencia — ListaSonora
Mide y compara tiempos de:
  G1a: búsqueda secuencial vs binaria sobre el catálogo
  G1b: ordenación por inserción vs merge sort
  G2:  duración_total iterativa vs recursiva
Genera gráficas PNG en eficiencia/graficas/.
"""

import sys
import os
import random
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from cancion import Cancion
from estructuras import ListaDoble

try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    MATPLOTLIB = True
except ImportError:
    MATPLOTLIB = False
    print("matplotlib no disponible; se omiten las gráficas")

REPETICIONES = 5
GRAFICAS_DIR = os.path.join(os.path.dirname(__file__), 'graficas')

# ---------------------------------------------------------------------------
# Generador de catálogos sintéticos
# ---------------------------------------------------------------------------

def generar_catalogo(n):
    """Devuelve una list de n Cancion con ids únicos C0001..C9999."""
    ids = random.sample([f"C{i:04d}" for i in range(1, 10000)], n)
    ids.sort()
    artistas = ["Artista A", "Artista B", "Artista C", "Artista D"]
    titulos  = ["Titulo X", "Titulo Y", "Titulo Z", "Titulo W"]
    return [Cancion(ids[i], random.choice(titulos), random.choice(artistas),
                    random.randint(60, 600)) for i in range(n)]


# ---------------------------------------------------------------------------
# G1a: búsqueda secuencial vs binaria
# ---------------------------------------------------------------------------

def busqueda_secuencial(catalogo, id_objetivo):
    for c in catalogo:
        if c.id == id_objetivo:
            return c
    return None


def busqueda_binaria(catalogo, id_objetivo):
    izq, der = 0, len(catalogo) - 1
    while izq <= der:
        mid = (izq + der) // 2
        if catalogo[mid].id == id_objetivo:
            return catalogo[mid]
        elif catalogo[mid].id < id_objetivo:
            izq = mid + 1
        else:
            der = mid - 1
    return None


def medir_busqueda(tamanios):
    t_sec, t_bin = [], []
    for n in tamanios:
        catalogo = generar_catalogo(n)
        objetivo = catalogo[n // 2].id  # elemento en el medio (peor caso sec.)

        # secuencial
        inicio = time.perf_counter()
        for _ in range(REPETICIONES):
            busqueda_secuencial(catalogo, objetivo)
        t_sec.append((time.perf_counter() - inicio) / REPETICIONES * 1e6)

        # binaria
        inicio = time.perf_counter()
        for _ in range(REPETICIONES):
            busqueda_binaria(catalogo, objetivo)
        t_bin.append((time.perf_counter() - inicio) / REPETICIONES * 1e6)

    return t_sec, t_bin


# ---------------------------------------------------------------------------
# G1b: inserción sort vs merge sort
# ---------------------------------------------------------------------------

def _copiar_lista(catalogo):
    """Crea una ListaDoble con copias de las canciones del catálogo."""
    lista = ListaDoble()
    for c in catalogo:
        lista.insertar_final(c)
    return lista


def _clave_titulo(c):
    return c.titulo


def insercion_sort_lista(lista):
    if lista.primero is None:
        return
    ordenado = None
    actual = lista.primero
    while actual is not None:
        siguiente = actual.sig
        actual.sig = None
        if ordenado is None or _clave_titulo(actual.dato) < _clave_titulo(ordenado.dato):
            actual.sig = ordenado
            ordenado = actual
        else:
            pos = ordenado
            while pos.sig is not None and _clave_titulo(pos.sig.dato) <= _clave_titulo(actual.dato):
                pos = pos.sig
            actual.sig = pos.sig
            pos.sig = actual
        actual = siguiente
    lista.primero = ordenado


def _partir(cabeza):
    lento, rapido = cabeza, cabeza.sig
    while rapido is not None and rapido.sig is not None:
        lento = lento.sig
        rapido = rapido.sig.sig
    return lento


def _mezclar(izq, der):
    from estructuras import Nodo
    centinela = Nodo(None)
    cur = centinela
    while izq is not None and der is not None:
        if _clave_titulo(izq.dato) <= _clave_titulo(der.dato):
            cur.sig = izq; izq = izq.sig
        else:
            cur.sig = der; der = der.sig
        cur = cur.sig
    cur.sig = izq if izq is not None else der
    return centinela.sig


def _merge_sort_nodo(cabeza):
    if cabeza is None or cabeza.sig is None:
        return cabeza
    mitad = _partir(cabeza)
    siguiente_mitad = mitad.sig
    mitad.sig = None
    return _mezclar(_merge_sort_nodo(cabeza), _merge_sort_nodo(siguiente_mitad))


def merge_sort_lista(lista):
    if lista.n <= 1:
        return
    lista.primero = _merge_sort_nodo(lista.primero)
    nodo = lista.primero
    nodo.ant = None
    while nodo.sig is not None:
        nodo.sig.ant = nodo
        nodo = nodo.sig
    lista.ultimo = nodo


def medir_ordenacion(tamanios):
    t_ins, t_mrg = [], []
    for n in tamanios:
        catalogo = generar_catalogo(n)

        lista_ins = _copiar_lista(catalogo)
        inicio = time.perf_counter()
        for _ in range(REPETICIONES):
            lista_ins = _copiar_lista(catalogo)
            insercion_sort_lista(lista_ins)
        t_ins.append((time.perf_counter() - inicio) / REPETICIONES * 1e3)

        lista_mrg = _copiar_lista(catalogo)
        inicio = time.perf_counter()
        for _ in range(REPETICIONES):
            lista_mrg = _copiar_lista(catalogo)
            merge_sort_lista(lista_mrg)
        t_mrg.append((time.perf_counter() - inicio) / REPETICIONES * 1e3)

    return t_ins, t_mrg


# ---------------------------------------------------------------------------
# G2: duración_total iterativa vs recursiva
# ---------------------------------------------------------------------------

def duracion_total_iter(lista):
    total, nodo = 0, lista.primero
    while nodo is not None:
        total += nodo.dato.duracion
        nodo = nodo.sig
    return total


def duracion_total_rec(nodo):
    if nodo is None:
        return 0
    return nodo.dato.duracion + duracion_total_rec(nodo.sig)


def medir_duracion(tamanios):
    t_iter, t_rec = [], []
    old_limit = sys.getrecursionlimit()
    sys.setrecursionlimit(max(old_limit, max(tamanios) + 500))
    for n in tamanios:
        catalogo = generar_catalogo(n)
        lista = _copiar_lista(catalogo)

        inicio = time.perf_counter()
        for _ in range(REPETICIONES):
            duracion_total_iter(lista)
        t_iter.append((time.perf_counter() - inicio) / REPETICIONES * 1e6)

        inicio = time.perf_counter()
        for _ in range(REPETICIONES):
            duracion_total_rec(lista.primero)
        t_rec.append((time.perf_counter() - inicio) / REPETICIONES * 1e6)

    sys.setrecursionlimit(old_limit)
    return t_iter, t_rec


# ---------------------------------------------------------------------------
# Generación de gráficas
# ---------------------------------------------------------------------------

def guardar_grafica(tamanios, series, etiquetas, titulo, ylabel, nombre_fichero):
    if not MATPLOTLIB:
        return
    fig, ax = plt.subplots(figsize=(8, 5))
    for valores, etiqueta in zip(series, etiquetas):
        ax.plot(tamanios, valores, marker='o', label=etiqueta)
    ax.set_title(titulo)
    ax.set_xlabel("Tamaño de entrada (n)")
    ax.set_ylabel(ylabel)
    ax.legend()
    ax.grid(True, linestyle='--', alpha=0.5)
    ruta = os.path.join(GRAFICAS_DIR, nombre_fichero)
    fig.savefig(ruta, dpi=150, bbox_inches='tight')
    plt.close(fig)
    print(f"  Gráfica guardada: {ruta}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    os.makedirs(GRAFICAS_DIR, exist_ok=True)
    random.seed(42)

    print("=== G1a: Búsqueda secuencial vs binaria ===")
    tam_busqueda = [100, 500, 1000, 2000, 4000]
    t_sec, t_bin = medir_busqueda(tam_busqueda)
    for n, ts, tb in zip(tam_busqueda, t_sec, t_bin):
        print(f"  n={n:5d}  secuencial={ts:.2f} µs  binaria={tb:.4f} µs")
    guardar_grafica(tam_busqueda, [t_sec, t_bin],
                    ["Secuencial O(n)", "Binaria O(log n)"],
                    "Búsqueda secuencial vs binaria", "Tiempo (µs)",
                    "g1a_busqueda.png")

    print("\n=== G1b: Inserción sort vs Merge sort ===")
    tam_orden = [50, 100, 200, 400, 800]
    t_ins, t_mrg = medir_ordenacion(tam_orden)
    for n, ti, tm in zip(tam_orden, t_ins, t_mrg):
        print(f"  n={n:4d}  insercion={ti:.3f} ms  merge={tm:.3f} ms")
    guardar_grafica(tam_orden, [t_ins, t_mrg],
                    ["Inserción O(n²)", "Merge O(n log n)"],
                    "Inserción sort vs Merge sort", "Tiempo (ms)",
                    "g1b_ordenacion.png")

    print("\n=== G2: Duración total iterativa vs recursiva ===")
    tam_dur = [100, 300, 500, 700, 900]
    t_iter, t_rec = medir_duracion(tam_dur)
    for n, ti, tr in zip(tam_dur, t_iter, t_rec):
        print(f"  n={n:4d}  iterativa={ti:.2f} µs  recursiva={tr:.2f} µs")
    guardar_grafica(tam_dur, [t_iter, t_rec],
                    ["Iterativa O(n)", "Recursiva O(n)"],
                    "Duración total: iterativa vs recursiva", "Tiempo (µs)",
                    "g2_duracion.png")


if __name__ == '__main__':
    main()
