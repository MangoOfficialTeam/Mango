#!/bin/bash
# Commit 9 — 14:18 — insertar_final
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

    def insertar_final(self, dato):
        """Añade dato al final de la lista y devuelve el nodo creado.
        Precondición: ninguna (funciona también en lista vacía).
        Complejidad temporal: O(1). Accede directamente a self.ultimo.
        """
        nuevo = Nodo(dato)
        nuevo.ant = self.ultimo
        if self.ultimo is None:
            # Lista vacía: el nuevo nodo es también el primero.
            self.primero = nuevo
        else:
            self.ultimo.sig = nuevo
        self.ultimo = nuevo
        self.n += 1
        return nuevo
PYFILE

git add estructuras.py
git commit -m "Implementa insertar_final en O(1)"
git push
echo "✓ Commit 9 hecho"
