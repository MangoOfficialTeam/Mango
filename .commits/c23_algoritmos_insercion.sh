#!/bin/bash
# Commit 23 — 15:50 — algoritmos.py: insertion sort sobre ListaDoble
set -e
cd /home/marcos/proyectos/Mango-PEL

cat > algoritmos.py << 'PYFILE'
# algoritmos.py — Algoritmos de ordenación y búsqueda sobre listas y catálogos


def _desconectar(lista, nodo):
    """Quita nodo de su posición actual sin borrar sus punteros.
    Uso interno de ordenar_insercion.
    """
    if nodo.ant is not None:
        nodo.ant.sig = nodo.sig
    else:
        lista.primero = nodo.sig
    if nodo.sig is not None:
        nodo.sig.ant = nodo.ant
    else:
        lista.ultimo = nodo.ant


def _insertar_despues_nodo(lista, pos, nodo):
    """Inserta nodo ya existente justo después de pos (o al principio si pos is None).
    Uso interno de ordenar_insercion.
    """
    if pos is None:
        nodo.ant = None
        nodo.sig = lista.primero
        if lista.primero is not None:
            lista.primero.ant = nodo
        else:
            lista.ultimo = nodo
        lista.primero = nodo
    else:
        nodo.ant = pos
        nodo.sig = pos.sig
        if pos.sig is not None:
            pos.sig.ant = nodo
        else:
            lista.ultimo = nodo
        pos.sig = nodo


def ordenar_insercion(lista, clave=lambda x: x):
    """Ordena lista (ListaDoble) en su lugar usando inserción directa.

    Recorre la lista de izquierda a derecha. Para cada nodo, si no está
    en su posición correcta, se desvincula y se reinserta donde le toca
    dentro de la parte ya ordenada.

    Los nodos se mueven cambiando sus punteros, nunca se intercambian datos.
    La ordenación es estable: elementos con la misma clave conservan su
    orden relativo original.

    Argumentos:
        lista -- ListaDoble cuyos nodos se van a reordenar
        clave -- función que extrae el valor de comparación de cada dato
                 (por defecto usa el dato mismo)

    Complejidad temporal: O(n^2) en el caso peor y medio, O(n) si ya ordenada.
    Complejidad espacial: O(1). No se crean nodos adicionales.
    """
    if lista.es_vacia():
        return

    actual = lista.primero.sig   # el primer nodo ya está "ordenado"
    while actual is not None:
        siguiente = actual.sig   # avanzar antes de mover actual

        valor_actual = clave(actual.dato)
        # Buscar hacia atrás el primer nodo cuyo valor no supere al de actual.
        pos = actual.ant
        while pos is not None and clave(pos.dato) > valor_actual:
            pos = pos.ant

        if pos is not actual.ant:
            # actual debe moverse: lo desconectamos y lo reinsertamos.
            _desconectar(lista, actual)
            _insertar_despues_nodo(lista, pos, actual)

        actual = siguiente
PYFILE

python3 -m unittest discover -s pruebas -q
git add algoritmos.py
git commit -m "Crea algoritmos.py con insertion sort estable sobre ListaDoble"
git push
echo "✓ Commit 23 hecho"
