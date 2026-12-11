#!/bin/bash
# Commit 8 — 13:52 — es_vacia y __len__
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

    def es_vacia(self):
        """Devuelve True si la lista no tiene elementos.
        Complejidad temporal: O(1).
        """
        return self.n == 0

    def __len__(self):
        """Devuelve el número de elementos.
        Complejidad temporal: O(1).
        """
        return self.n
PYFILE

git add estructuras.py
git commit -m "Implementa es_vacia y __len__ en ListaDoble"
git push
echo "✓ Commit 8 hecho"
