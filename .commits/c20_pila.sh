#!/bin/bash
# Commit 20 — 13:55 — Clase Pila (push/pop/cima/es_vacia)
set -e
cd /home/marcos/proyectos/Mango-PEL

# Añadir Pila al final de estructuras.py
cat >> estructuras.py << 'PYFILE'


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
        """Desapila y devuelve el dato de la cima. O(1).
        Lanza IndexError si la pila está vacía.
        """
        if self.es_vacia():
            raise IndexError("pop en pila vacía")
        dato = self._cima.dato
        self._cima = self._cima.siguiente
        self._n -= 1
        return dato

    def cima(self):
        """Devuelve el dato de la cima sin desapilar. O(1).
        Lanza IndexError si la pila está vacía.
        """
        if self.es_vacia():
            raise IndexError("cima en pila vacía")
        return self._cima.dato
PYFILE

python3 -m unittest discover -s pruebas -q
git add estructuras.py
git commit -m "Añade la clase Pila LIFO con nodos enlazados propios"
git push
echo "✓ Commit 20 hecho"
