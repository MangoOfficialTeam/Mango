#!/bin/bash
# Commit 17 — 11:33 — insertar_en(i, dato): inserta en posición i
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

        Casos:
          - Caso 1: único nodo → lista queda vacía.
          - Caso 2: primer nodo, hay más → el segundo pasa a ser primero.
          - Caso 3: último nodo, hay más → el penúltimo pasa a ser último.
          - Caso 4: nodo interior → se puentea entre sus vecinos.

        Precondición: nodo pertenece a esta lista.
        Complejidad temporal: O(1). Solo se tocan los vecinos directos.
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

        Recorre la lista hasta llegar al nodo en posición i-1 y llama a
        insertar_despues. Si i == 0 inserta al principio reenlazando primero.

        Precondición: 0 <= i <= len(lista).
        Complejidad temporal: O(i) — recorre hasta i nodos.
        """
        if i < 0 or i > self.n:
            raise IndexError(f"índice {i} fuera de rango para lista de {self.n} elementos")
        if i == 0:
            # Insertar antes del primer nodo (o en lista vacía).
            nuevo = Nodo(dato)
            nuevo.sig = self.primero
            if self.primero is None:
                self.ultimo = nuevo
            else:
                self.primero.ant = nuevo
            self.primero = nuevo
            self.n += 1
            return nuevo
        # Avanzar hasta el nodo que quedará justo antes del nuevo.
        actual = self.primero
        for _ in range(i - 1):
            actual = actual.sig
        return self.insertar_despues(actual, dato)
PYFILE

python3 -m unittest discover -s pruebas -q
git add estructuras.py
git commit -m "Añade insertar_en(i, dato) con recorrido hasta la posición"
git push
echo "✓ Commit 17 hecho"
