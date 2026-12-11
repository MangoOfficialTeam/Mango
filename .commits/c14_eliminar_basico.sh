#!/bin/bash
# Commit 14 — 09:12 — eliminar: lista de un nodo y primer nodo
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
            return self.insertar_final(dato)
        if nodo is None:
            raise ValueError("nodo no puede ser None en una lista no vacía")
        nuevo = Nodo(dato)
        nuevo.ant = nodo              # 1. el nuevo apunta al nodo de la izquierda
        nuevo.sig = nodo.sig          # 2. guardamos nodo.sig ANTES de modificarlo
        if nodo.sig is None:
            self.ultimo = nuevo       # 3a.
        else:
            nodo.sig.ant = nuevo      # 3b.
        nodo.sig = nuevo              # 4. ahora sí actualizamos nodo.sig
        self.n += 1
        return nuevo

    def eliminar(self, nodo):
        """Elimina nodo de la lista.

        Casos tratados aquí (casos 1 y 2):
          - Caso 1: la lista tiene un único nodo → la lista queda vacía.
          - Caso 2: nodo es el primero y hay más nodos → el segundo pasa a ser primero.

        Precondición: nodo pertenece a esta lista.
        Complejidad temporal: O(1). Solo se tocan los vecinos directos.
        """
        if self.primero is self.ultimo:
            # Caso 1: único nodo en la lista.
            self.primero = None
            self.ultimo = None
        elif nodo is self.primero:
            # Caso 2: eliminar el primer nodo (tiene sucesor).
            self.primero = nodo.sig
            self.primero.ant = None
        else:
            # Casos 3 y 4 se implementarán a continuación.
            raise NotImplementedError("eliminar: caso no implementado todavía")
        self.n -= 1
        nodo.ant = None
        nodo.sig = None
PYFILE

python3 -m unittest discover -s pruebas -q
git add estructuras.py
git commit -m "Implementa eliminar para lista de un nodo y para el primer nodo"
git push
echo "✓ Commit 14 hecho"
