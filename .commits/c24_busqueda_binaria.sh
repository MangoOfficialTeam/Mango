#!/bin/bash
# Commit 24 — 16:35 — algoritmos.py: búsqueda binaria iterativa sobre lista ordenada
set -e
cd /home/marcos/proyectos/Mango-PEL

cat >> algoritmos.py << 'PYFILE'


def busqueda_binaria(lista, clave_objetivo, clave=lambda x: x):
    """Busca en lista (ListaDoble ordenada) el nodo cuya clave == clave_objetivo.

    Implementa búsqueda binaria iterativa usando dos índices (izq y der)
    y recorriendo la lista hasta el nodo del medio en cada iteración.

    Precondición: lista está ordenada en orden creciente según clave.
    Devuelve el nodo encontrado o None si no existe.

    Complejidad temporal: O(n) — la lista enlazada no tiene acceso aleatorio,
    pero el número de comparaciones es O(log n) si se pudiera saltar al medio;
    el recorrido real es O(n) en el peor caso.
    """
    izq = 0
    der = len(lista) - 1

    while izq <= der:
        mid = (izq + der) // 2

        # Avanzar hasta el nodo en posición mid.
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
PYFILE

python3 -m unittest discover -s pruebas -q
git add algoritmos.py
git commit -m "Añade busqueda_binaria iterativa a algoritmos.py"
git push
echo "✓ Commit 24 hecho"
