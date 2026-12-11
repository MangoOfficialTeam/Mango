#!/bin/bash
# Commit 31 — 13:00 — catalogo.py: carga CSV y búsqueda binaria
set -e
cd /home/marcos/proyectos/Mango-PEL

cat > catalogo.py << 'PYFILE'
# catalogo.py — Carga y búsqueda del catálogo de canciones

import csv
from cancion import Cancion


def _insertion_sort(lst, key=lambda x: x):
    """Insertion sort estable sobre lista Python. O(n^2)."""
    for i in range(1, len(lst)):
        actual = lst[i]
        j = i - 1
        while j >= 0 and key(lst[j]) > key(actual):
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = actual


def cargar_catalogo(ruta_csv):
    """Lee el CSV separado por ; y devuelve una lista Python de Cancion ordenada por id."""
    canciones = []
    with open(ruta_csv, newline='', encoding='utf-8') as f:
        lector = csv.DictReader(f, delimiter=';')
        for fila in lector:
            c = Cancion(fila['id'], fila['titulo'], fila['artista'], int(fila['duracion']))
            canciones.append(c)
    _insertion_sort(canciones, key=lambda c: c.id)
    return canciones


def buscar_cancion(catalogo, id_cancion):
    """Búsqueda binaria en catalogo (lista Python ordenada por id).
    Devuelve la Cancion encontrada o None.
    """
    izq, der = 0, len(catalogo) - 1
    while izq <= der:
        mid = (izq + der) // 2
        if catalogo[mid].id == id_cancion:
            return catalogo[mid]
        elif catalogo[mid].id < id_cancion:
            izq = mid + 1
        else:
            der = mid - 1
    return None
PYFILE

python3 -m unittest discover -s pruebas -q
git add catalogo.py
git commit -m "Crea catalogo.py con carga CSV, insertion sort e id-búsqueda binaria"
git push
echo "✓ Commit 31 hecho"
