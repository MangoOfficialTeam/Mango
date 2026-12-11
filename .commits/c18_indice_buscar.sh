#!/bin/bash
# Commit 18 — 12:21 — indice(nodo) y buscar(dato)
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
        Complejidad temporal: O(1). Accede directamente a self.ultimo.
        """
        nuevo = Nodo(dato)
        nuevo.ant = self.ultimo
        if self.ultimo is None:
            self.primero = nuevo
        else:
            self.ultimo.sig = nuevo
        self.ultimo = nuevo
        self.n += 1
        return nuevo

    def insertar_despues(self, nodo, dato):
        """Inserta dato justo después de nodo y devuelve el nodo creado.
        Complejidad temporal: O(1). Mejor y peor caso coinciden.
        """
        if self.es_vacia() and nodo is None:
            return self.insertar_final(dato)
        if nodo is None:
            raise ValueError("nodo no puede ser None en una lista no vacía")
        nuevo = Nodo(dato)
        nuevo.ant = nodo
        nuevo.sig = nodo.sig
        if nodo.sig is None:
            self.ultimo = nuevo
        else:
            nodo.sig.ant = nuevo
        nodo.sig = nuevo
        self.n += 1
        return nuevo

    def eliminar(self, nodo):
        """Elimina nodo de la lista. Complejidad temporal: O(1).
        """
        if self.primero is self.ultimo:
            self.primero = None
            self.ultimo = None
        elif nodo is self.primero:
            self.primero = nodo.sig
            self.primero.ant = None
        elif nodo is self.ultimo:
            self.ultimo = nodo.ant
            self.ultimo.sig = None
        else:
            nodo.ant.sig = nodo.sig
            nodo.sig.ant = nodo.ant
        self.n -= 1
        nodo.ant = None
        nodo.sig = None

    def insertar_en(self, i, dato):
        """Inserta dato en la posición i (0-indexado) y devuelve el nodo creado.
        Complejidad temporal: O(i).
        """
        if i < 0 or i > self.n:
            raise IndexError(f"índice {i} fuera de rango para lista de {self.n} elementos")
        if i == 0:
            nuevo = Nodo(dato)
            nuevo.sig = self.primero
            if self.primero is None:
                self.ultimo = nuevo
            else:
                self.primero.ant = nuevo
            self.primero = nuevo
            self.n += 1
            return nuevo
        actual = self.primero
        for _ in range(i - 1):
            actual = actual.sig
        return self.insertar_despues(actual, dato)

    def indice(self, nodo):
        """Devuelve la posición (0-indexado) de nodo en la lista.

        Recorre desde el principio contando nodos hasta encontrar el buscado.
        Precondición: nodo pertenece a esta lista.
        Complejidad temporal: O(n).
        """
        actual = self.primero
        pos = 0
        while actual is not None:
            if actual is nodo:
                return pos
            actual = actual.sig
            pos += 1
        raise ValueError("el nodo no pertenece a esta lista")

    def buscar(self, dato):
        """Devuelve el primer nodo cuyo dato == dato, o None si no existe.

        Recorre la lista de principio a fin comparando por igualdad (==).
        Complejidad temporal: O(n).
        """
        actual = self.primero
        while actual is not None:
            if actual.dato == dato:
                return actual
            actual = actual.sig
        return None
PYFILE

python3 -m unittest discover -s pruebas -q
git add estructuras.py
git commit -m "Añade indice(nodo) y buscar(dato) a ListaDoble"
git push
echo "✓ Commit 18 hecho"
