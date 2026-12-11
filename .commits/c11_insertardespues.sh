#!/bin/bash
# Commit 11 — 15:22 — insertar_despues (3 casos)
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

    def insertar_despues(self, nodo, dato):
        """Inserta dato justo después de nodo y devuelve el nodo creado.

        Casos:
          - nodo es None y la lista está vacía: inserta como único elemento.
          - nodo es el último: el nuevo nodo pasa a ser el último.
          - nodo está en medio: el nuevo queda entre nodo y nodo.sig.

        Precondición: nodo pertenece a esta lista, o (nodo is None y es_vacia()).
        Postcondición: len(lista) aumenta en 1 y el nuevo nodo queda en posición correcta.
        Complejidad temporal: O(1). Mejor y peor caso coinciden.
        """
        if self.es_vacia() and nodo is None:
            # Caso especial: insertar en lista vacía.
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
PYFILE

python3 -m unittest discover -s pruebas -q
git add estructuras.py
git commit -m "Implementa insertar_despues en sus tres casos"
git push
echo "✓ Commit 11 hecho"
