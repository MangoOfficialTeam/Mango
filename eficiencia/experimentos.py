# experimentos.py - parte G2 (eficiencia)
# se ejecuta desde la raiz del proyecto: python eficiencia/experimentos.py

import random
import sys
import time

RAIZ = __file__.replace("\\", "/").rsplit("/", 2)[0]  # carpeta padre de eficiencia/
sys.path.insert(0, RAIZ)  # asi se pueden importar los modulos del proyecto

import algoritmos
from cancion import Cancion
from catalogo import buscar_cancion, buscar_cancion_rec
from estructuras import ListaDoble

TAMANOS = [500, 1000, 2000, 4000, 8000]
REPETICIONES = 5
BUSQUEDAS = 1000  # una sola busqueda es demasiado rapida para medirla
INSERCIONES = 100  # pocas, para que n casi no cambie mientras se mide
SEMILLA = 2026  # fija para medir siempre los mismos datos


def medir(funcion, preparar=None, repeticiones=REPETICIONES):
    """Tiempo medio en segundos de funcion.
    Si hay preparar se llama antes, fuera del cronometro, y lo que devuelve se le pasa a funcion.
    """
    total = 0.0
    for _ in range(repeticiones):
        datos = None
        if preparar is not None:
            datos = preparar()  # esto no cuenta en el tiempo
        inicio = time.perf_counter()
        if preparar is None:
            funcion()
        else:
            funcion(datos)
        total += time.perf_counter() - inicio
    return total / repeticiones


def razon(tiempos, i):
    """t(n) / t(n anterior). Como n se duplica, O(n) da mas o menos x2 y O(n^2) da x4."""
    if i == 0 or tiempos[i - 1] == 0:
        return "-"
    return "x%.2f" % (tiempos[i] / tiempos[i - 1])


def id_existente(k):
    return "C%07d" % (2 * k)  # pares: son los que estan en el catalogo


def id_inexistente(k):
    return "C%07d" % (2 * k + 1)  # impares: no estan nunca


def cancion_aleatoria(gen, id_cancion):
    titulo = "Tema %05d" % gen.randrange(100000)
    artista = "Artista %02d" % gen.randrange(50)  # 50 artistas, asi hay muchos repetidos
    duracion = gen.randrange(60, 600)  # entre 1:00 y 9:59
    return Cancion(id_cancion, titulo, artista, duracion)


def generar_catalogo(gen, m):
    """Catalogo de m canciones, ya ordenado por id (como lo deja cargar_catalogo)."""
    catalogo = []
    for k in range(m):
        catalogo.append(cancion_aleatoria(gen, id_existente(k)))
    return catalogo


def generar_lista(canciones):
    lista = ListaDoble()
    for c in canciones:
        lista.insertar_final(c)
    return lista


def imprimir_tabla(titulo, cabeceras, filas):
    """Imprime la tabla por pantalla y la devuelve en Markdown para pegarla en el informe."""
    anchos = []
    for cab in cabeceras:
        anchos.append(len(cab))
    for fila in filas:
        for j in range(len(fila)):
            if len(fila[j]) > anchos[j]:
                anchos[j] = len(fila[j])

    print()
    print(titulo)
    print("  ".join(cabeceras[j].rjust(anchos[j]) for j in range(len(cabeceras))))
    print("  ".join("-" * a for a in anchos))
    for fila in filas:
        print("  ".join(fila[j].rjust(anchos[j]) for j in range(len(fila))))

    md = "### " + titulo + "\n\n"
    md += "| " + " | ".join(cabeceras) + " |\n"
    md += "|" + "---:|" * len(cabeceras) + "\n"  # numeros alineados a la derecha
    for fila in filas:
        md += "| " + " | ".join(fila) + " |\n"
    return md


def buscar_todos(buscar, catalogo, ids):
    for id_cancion in ids:
        buscar(catalogo, id_cancion)


def tabla_busquedas(titulo, generar_id):
    """Mide las tres busquedas con BUSQUEDAS ids sacados de generar_id."""
    gen = random.Random(SEMILLA)
    funciones = [algoritmos.busqueda_secuencial, buscar_cancion, buscar_cancion_rec]
    tiempos = [[], [], []]  # una lista por funcion, en el mismo orden
    filas = []
    for i in range(len(TAMANOS)):
        m = TAMANOS[i]
        catalogo = generar_catalogo(gen, m)
        ids = [generar_id(gen.randrange(m)) for _ in range(BUSQUEDAS)]  # los mismos para las tres
        fila = [str(m)]
        for j in range(len(funciones)):
            t = medir(lambda: buscar_todos(funciones[j], catalogo, ids))
            tiempos[j].append(t)
            fila.append("%.3f" % (t * 1000))  # en milisegundos
            fila.append(razon(tiempos[j], i))
        filas.append(fila)
    cabeceras = ["m", "secuencial (ms)", "razon", "binaria it. (ms)", "razon", "binaria rec. (ms)", "razon"]
    return imprimir_tabla(titulo, cabeceras, filas)


def experimento_1():
    """Busqueda secuencial O(m) contra binaria O(log m) en el catalogo."""
    md = tabla_busquedas("Experimento 1a: %d ids que existen" % BUSQUEDAS, id_existente)
    md += "\n"
    md += tabla_busquedas("Experimento 1b: %d ids que no existen" % BUSQUEDAS, id_inexistente)
    return md


def preparar_lista_doble(canciones):
    """Devuelve la lista y su nodo central. Buscar el centro es O(n), por eso no se mide."""
    lista = generar_lista(canciones)
    nodo = lista.primero
    for _ in range(len(canciones) // 2 - 1):
        nodo = nodo.sig
    return lista, nodo


def insertar_en_lista_doble(datos, cancion):
    lista, nodo = datos
    for _ in range(INSERCIONES):
        lista.insertar_despues(nodo, cancion)


def insertar_en_list(lista, cancion, medio):
    for _ in range(INSERCIONES):
        lista.insert(medio, cancion)  # mueve los punteros que hay detras del hueco


def experimento_4():
    """Insertar en medio: insertar_despues O(1) contra list.insert O(n)."""
    gen = random.Random(SEMILLA)
    nueva = cancion_aleatoria(gen, id_inexistente(0))
    t_doble = []
    t_list = []
    filas = []
    for i in range(len(TAMANOS)):
        n = TAMANOS[i]
        canciones = generar_catalogo(gen, n)
        t_doble.append(medir(lambda datos: insertar_en_lista_doble(datos, nueva),
                             lambda: preparar_lista_doble(canciones), 50))
        t_list.append(medir(lambda datos: insertar_en_list(datos, nueva, n // 2),
                            lambda: canciones[:], 50))  # copia nueva en cada repeticion
        filas.append([str(n), "%.2f" % (t_doble[i] * 1000000), razon(t_doble, i),
                      "%.2f" % (t_list[i] * 1000000), razon(t_list, i)])
    cabeceras = ["n", "insertar_despues (us)", "razon", "list.insert (us)", "razon"]
    return imprimir_tabla("Experimento 4: %d inserciones en medio" % INSERCIONES, cabeceras, filas)


def main():
    print("Experimentos de eficiencia - ListaSonora")
    print("Tamaños:", TAMANOS, "- repeticiones:", REPETICIONES)
    experimento_1()
    experimento_4()


if __name__ == "__main__":
    main()
