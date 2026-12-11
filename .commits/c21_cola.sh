#!/bin/bash
# Commit 21 — 14:30 — Clase Cola (encolar/desencolar/frente/es_vacia)
set -e
cd /home/marcos/proyectos/Mango-PEL

# Añadir Cola al final de estructuras.py
cat >> estructuras.py << 'PYFILE'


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
            # Cola vacía: el nuevo nodo es frente y final a la vez.
            self.frente = nuevo
        else:
            self.final.sig = nuevo
        self.final = nuevo
        self._n += 1

    def desencolar(self):
        """Elimina y devuelve el dato del frente de la cola. O(1).
        Lanza IndexError si la cola está vacía.
        """
        if self.es_vacia():
            raise IndexError("desencolar en cola vacía")
        dato = self.frente.dato
        self.frente = self.frente.sig
        if self.frente is None:
            # La cola ha quedado vacía.
            self.final = None
        self._n -= 1
        return dato

    def ver_frente(self):
        """Devuelve el dato del frente sin desencolar. O(1).
        Lanza IndexError si la cola está vacía.
        """
        if self.es_vacia():
            raise IndexError("ver_frente en cola vacía")
        return self.frente.dato
PYFILE

python3 -m unittest discover -s pruebas -q
git add estructuras.py
git commit -m "Añade la clase Cola FIFO con frente y final enlazados"
git push
echo "✓ Commit 21 hecho"
