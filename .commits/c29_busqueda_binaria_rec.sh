#!/bin/bash
# Commit 29 — 11:25 — algoritmos.py: búsqueda binaria recursiva (D4)
set -e
cd /home/marcos/proyectos/Mango-PEL

cat > algoritmos.py << 'PYFILE'
# algoritmos.py — Algoritmos de ordenación y búsqueda sobre listas y catálogos


def _desconectar(lista, nodo):
    """Quita nodo de su posición sin borrar sus punteros. Uso interno."""
    if nodo.ant is not None:
        nodo.ant.sig = nodo.sig
    else:
        lista.primero = nodo.sig
    if nodo.sig is not None:
        nodo.sig.ant = nodo.ant
    else:
        lista.ultimo = nodo.ant


def _insertar_despues_nodo(lista, pos, nodo):
    """Reenlaza nodo ya existente después de pos (o al principio si None). Uso interno."""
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
    """Ordena lista (ListaDoble) usando inserción directa. Estable. O(n^2).

    Mueve los nodos reenlazando punteros, nunca intercambia datos.
    """
    if lista.es_vacia():
        return

    actual = lista.primero.sig
    while actual is not None:
        siguiente = actual.sig
        valor_actual = clave(actual.dato)
        pos = actual.ant
        while pos is not None and clave(pos.dato) > valor_actual:
            pos = pos.ant
        if pos is not actual.ant:
            _desconectar(lista, actual)
            _insertar_despues_nodo(lista, pos, actual)
        actual = siguiente


def busqueda_binaria(lista, clave_objetivo, clave=lambda x: x):
    """Busca en lista (ListaDoble ordenada) el nodo con clave == clave_objetivo.
    Versión iterativa. Devuelve el nodo o None.
    """
    izq = 0
    der = len(lista) - 1
    while izq <= der:
        mid = (izq + der) // 2
        nodo_mid = lista.primero
        for _ in range(mid):
            nodo_mid = nodo_mid.sig
        valor_mid = clave(nodo_mid.dato)
        if valor_mid == clave_objetivo:
            return nodo_mid
        elif valor_mid < clave_objetivo:
            izq = mid + 1
        else:
            der = mid - 1
    return None


def busqueda_binaria_rec(lista, clave_objetivo, clave=lambda x: x,
                         izq=None, der=None, _inicio=True):
    """Búsqueda binaria recursiva en lista (ListaDoble ordenada) (D4).

    Llamada pública: busqueda_binaria_rec(lista, clave_objetivo).
    izq y der son índices enteros que delimitan el rango de búsqueda.

    D4-b: izq > der → no encontrado, devuelve None.
    D4-r: calcula mid, compara y llama solo con la mitad correcta.

    Devuelve el nodo encontrado o None.
    """
    if _inicio:
        izq = 0
        der = len(lista) - 1

    if izq > der:
        return None

    mid = (izq + der) // 2

    # Avanzar hasta el nodo en posición mid.
    nodo_mid = lista.primero
    for _ in range(mid):
        nodo_mid = nodo_mid.sig

    valor_mid = clave(nodo_mid.dato)
    if valor_mid == clave_objetivo:
        return nodo_mid
    elif valor_mid < clave_objetivo:
        return busqueda_binaria_rec(lista, clave_objetivo, clave,
                                    mid + 1, der, _inicio=False)
    else:
        return busqueda_binaria_rec(lista, clave_objetivo, clave,
                                    izq, mid - 1, _inicio=False)
PYFILE

python3 -m unittest discover -s pruebas -q
git add algoritmos.py
git commit -m "Añade busqueda_binaria_rec recursiva (D4) a algoritmos.py"
git push
echo "✓ Commit 29 hecho"
