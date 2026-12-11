#!/bin/bash
# Commit 26 — 09:05 — Métodos recursivos D1: duracion_total_rec e iterativo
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
        self.n = 0

    def es_vacia(self):
        """Devuelve True si la lista no tiene elementos. O(1)."""
        return self.n == 0

    def __len__(self):
        """Devuelve el número de elementos. O(1)."""
        return self.n

    def insertar_final(self, dato):
        """Añade dato al final de la lista y devuelve el nodo creado. O(1)."""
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
        """Inserta dato justo después de nodo y devuelve el nodo creado. O(1)."""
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
        """Elimina nodo de la lista. O(1)."""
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
        """Inserta dato en la posición i (0-indexado) y devuelve el nodo creado. O(i)."""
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
        """Devuelve la posición (0-indexado) de nodo en la lista. O(n)."""
        actual = self.primero
        pos = 0
        while actual is not None:
            if actual is nodo:
                return pos
            actual = actual.sig
            pos += 1
        raise ValueError("el nodo no pertenece a esta lista")

    def buscar(self, dato):
        """Devuelve el primer nodo cuyo dato == dato, o None si no existe. O(n)."""
        actual = self.primero
        while actual is not None:
            if actual.dato == dato:
                return actual
            actual = actual.sig
        return None

    # -------------------------------------------------------------------------
    # Métodos recursivos (sección D del enunciado)
    # -------------------------------------------------------------------------

    def duracion_total_rec(self, nodo=None, _inicio=True):
        """Suma las duraciones de las canciones desde nodo hasta el final (D1).

        Llamada pública: lista.duracion_total_rec() sin argumentos.
        Caso base:      nodo is None → devuelve 0.
        Caso recursivo: duracion(nodo) + duracion_total_rec(nodo.sig).

        Complejidad temporal: O(n).
        """
        if _inicio:
            nodo = self.primero
        if nodo is None:
            return 0
        return nodo.dato.duracion + self.duracion_total_rec(nodo.sig, _inicio=False)

    def duracion_total(self):
        """Suma las duraciones de todas las canciones (versión iterativa). O(n)."""
        total = 0
        actual = self.primero
        while actual is not None:
            total += actual.dato.duracion
            actual = actual.sig
        return total


class _NodoPila:
    """Nodo interno de la Pila enlazada."""

    def __init__(self, dato, siguiente=None):
        self.dato = dato
        self.siguiente = siguiente


class Pila:
    """Pila LIFO implementada con nodos enlazados propios.

    La cima está en la cabeza de la cadena de nodos para que push y pop
    sean O(1) sin acceder al final de ninguna secuencia.

    Atributos:
        _cima -- nodo en el tope de la pila (None si está vacía)
        _n    -- número de elementos
    """

    def __init__(self):
        self._cima = None
        self._n = 0

    def es_vacia(self):
        """Devuelve True si la pila está vacía. O(1)."""
        return self._n == 0

    def __len__(self):
        """Devuelve el número de elementos. O(1)."""
        return self._n

    def push(self, dato):
        """Apila dato en la cima. O(1)."""
        self._cima = _NodoPila(dato, self._cima)
        self._n += 1

    def pop(self):
        """Desapila y devuelve el dato de la cima. O(1)."""
        if self.es_vacia():
            raise IndexError("pop en pila vacía")
        dato = self._cima.dato
        self._cima = self._cima.siguiente
        self._n -= 1
        return dato

    def cima(self):
        """Devuelve el dato de la cima sin desapilar. O(1)."""
        if self.es_vacia():
            raise IndexError("cima en pila vacía")
        return self._cima.dato


class _NodoCola:
    """Nodo interno de la Cola enlazada."""

    def __init__(self, dato):
        self.dato = dato
        self.sig = None


class Cola:
    """Cola FIFO implementada con nodos enlazados propios.

    Se mantienen referencias al frente y al final para que encolar y
    desencolar sean ambas O(1).

    Atributos:
        frente -- nodo en el frente (el próximo a salir); None si vacía
        final  -- nodo en el final (el último en entrar);  None si vacía
        _n     -- número de elementos
    """

    def __init__(self):
        self.frente = None
        self.final = None
        self._n = 0

    def es_vacia(self):
        """Devuelve True si la cola está vacía. O(1)."""
        return self._n == 0

    def __len__(self):
        """Devuelve el número de elementos. O(1)."""
        return self._n

    def encolar(self, dato):
        """Añade dato al final de la cola. O(1)."""
        nuevo = _NodoCola(dato)
        if self.final is None:
            self.frente = nuevo
        else:
            self.final.sig = nuevo
        self.final = nuevo
        self._n += 1

    def desencolar(self):
        """Elimina y devuelve el dato del frente de la cola. O(1)."""
        if self.es_vacia():
            raise IndexError("desencolar en cola vacía")
        dato = self.frente.dato
        self.frente = self.frente.sig
        if self.frente is None:
            self.final = None
        self._n -= 1
        return dato

    def ver_frente(self):
        """Devuelve el dato del frente sin desencolar. O(1)."""
        if self.es_vacia():
            raise IndexError("ver_frente en cola vacía")
        return self.frente.dato
PYFILE

python3 -m unittest discover -s pruebas -q
git add estructuras.py
git commit -m "Añade duracion_total_rec (D1) y duracion_total a ListaDoble"
git push
echo "✓ Commit 26 hecho"
