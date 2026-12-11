#!/bin/bash
# Commit 7 — 13:25 — ListaDoble.__init__
set -e
cd /home/marcos/proyectos/Mango-PEL

cat > estructuras.py << 'PYFILE'
# estructuras.py — Nodo, ListaDoble, Pila y Cola para el reproductor ListaSonora


class Nodo:
    """Nodo de una lista doblemente enlazada.

    Cada nodo guarda un dato y dos referencias: al nodo anterior (ant)
    y al nodo siguiente (sig). None indica que no hay vecino en ese lado.
    """

    def __init__(self, dato):
        self.dato = dato
        self.ant = None   # nodo anterior en la lista
        self.sig = None   # nodo siguiente en la lista


class ListaDoble:
    """Lista doblemente enlazada sin cabecera ni circularidad.

    Implementa el TAD ListaReproduccion con nodos enlazados propios.
    No usa list, dict ni deque para guardar los elementos.

    Atributos:
        primero -- referencia al primer nodo (None si la lista está vacía)
        ultimo  -- referencia al último nodo (None si la lista está vacía)
        n       -- número de elementos
    """

    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.n = 0        # número de elementos
PYFILE

git add estructuras.py
git commit -m "Añade ListaDoble con primero, ultimo y n"
git push
echo "✓ Commit 7 hecho"
