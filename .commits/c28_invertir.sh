#!/bin/bash
# Commit 28 — 10:40 — Método recursivo D3: invertir la lista
set -e
cd /home/marcos/proyectos/Mango-PEL

cat > estructuras.py << 'PYFILE'
# estructuras.py — Nodo, ListaDoble, Pila y Cola para el reproductor ListaSonora


class Nodo:
    """Nodo de una lista doblemente enlazada."""

    def __init__(self, dato):
        self.dato = dato
        self.ant = None
        self.sig = None


class ListaDoble:
    """Lista doblemente enlazada sin cabecera ni circularidad."""

    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.n = 0

    def es_vacia(self):
        return self.n == 0

    def __len__(self):
        return self.n

    def insertar_final(self, dato):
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
        if i < 0 or i > self.n:
            raise IndexError(f"índice {i} fuera de rango")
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
        actual = self.primero
        pos = 0
        while actual is not None:
            if actual is nodo:
                return pos
            actual = actual.sig
            pos += 1
        raise ValueError("el nodo no pertenece a esta lista")

    def buscar(self, dato):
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
        """Suma de duraciones desde nodo (D1). O(n)."""
        if _inicio:
            nodo = self.primero
        if nodo is None:
            return 0
        return nodo.dato.duracion + self.duracion_total_rec(nodo.sig, _inicio=False)

    def duracion_total(self):
        """Suma de duraciones iterativa. O(n)."""
        total = 0
        actual = self.primero
        while actual is not None:
            total += actual.dato.duracion
            actual = actual.sig
        return total

    def canciones_de(self, artista, nodo=None, _inicio=True):
        """Canciones del artista (D2). O(n)."""
        if _inicio:
            nodo = self.primero
        if nodo is None:
            return []
        resto = self.canciones_de(artista, nodo.sig, _inicio=False)
        if nodo.dato.artista == artista:
            return [nodo.dato] + resto
        return resto

    def invertir(self, nodo=None, _inicio=True):
        """Invierte el orden de los nodos en su lugar (D3).

        Recorre la lista recursivamente hasta el final y, en la vuelta,
        intercambia los punteros ant y sig de cada nodo.
        Al terminar, actualiza self.primero y self.ultimo.

        D3-b: nodo is None → no hace nada.
        D3-r: invertir(nodo.sig) ; intercambiar(nodo.ant, nodo.sig).

        Complejidad temporal: O(n). No crea nodos nuevos.
        """
        if _inicio:
            if self.es_vacia():
                return
            # El último nodo pasará a ser el primero tras invertir.
            nuevo_primero = self.ultimo
            nodo = self.primero
            self._invertir_rec(nodo)
            self.primero = nuevo_primero
            # El último es el nodo cuyo sig es None después del intercambio,
            # que es el antiguo primero (ya apuntado por el primer nodo original).
            # Recorremos para actualizar self.ultimo.
            actual = self.primero
            while actual.sig is not None:
                actual = actual.sig
            self.ultimo = actual
        # (la lógica recursiva está en _invertir_rec)

    def _invertir_rec(self, nodo):
        """Auxiliar recursivo de invertir: intercambia ant y sig de nodo."""
        if nodo is None:
            return
        self._invertir_rec(nodo.sig)
        # Intercambiamos ant y sig.
        nodo.ant, nodo.sig = nodo.sig, nodo.ant


class _NodoPila:
    def __init__(self, dato, siguiente=None):
        self.dato = dato
        self.siguiente = siguiente


class Pila:
    """Pila LIFO con nodos enlazados propios."""

    def __init__(self):
        self._cima = None
        self._n = 0

    def es_vacia(self):
        return self._n == 0

    def __len__(self):
        return self._n

    def push(self, dato):
        self._cima = _NodoPila(dato, self._cima)
        self._n += 1

    def pop(self):
        if self.es_vacia():
            raise IndexError("pop en pila vacía")
        dato = self._cima.dato
        self._cima = self._cima.siguiente
        self._n -= 1
        return dato

    def cima(self):
        if self.es_vacia():
            raise IndexError("cima en pila vacía")
        return self._cima.dato


class _NodoCola:
    def __init__(self, dato):
        self.dato = dato
        self.sig = None


class Cola:
    """Cola FIFO con nodos enlazados propios."""

    def __init__(self):
        self.frente = None
        self.final = None
        self._n = 0

    def es_vacia(self):
        return self._n == 0

    def __len__(self):
        return self._n

    def encolar(self, dato):
        nuevo = _NodoCola(dato)
        if self.final is None:
            self.frente = nuevo
        else:
            self.final.sig = nuevo
        self.final = nuevo
        self._n += 1

    def desencolar(self):
        if self.es_vacia():
            raise IndexError("desencolar en cola vacía")
        dato = self.frente.dato
        self.frente = self.frente.sig
        if self.frente is None:
            self.final = None
        self._n -= 1
        return dato

    def ver_frente(self):
        if self.es_vacia():
            raise IndexError("ver_frente en cola vacía")
        return self.frente.dato
PYFILE

python3 -m unittest discover -s pruebas -q
git add estructuras.py
git commit -m "Añade invertir recursivo (D3) a ListaDoble"
git push
echo "✓ Commit 28 hecho"
