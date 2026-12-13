class NodoSimple:
    """Nodo de una estructura enlazada simple (pila o cola)."""

    def __init__(self, dato, sig=None):
        self.dato = dato
        self.sig = sig


class Pila:
    """
    TAD Pila enlazada (LIFO) implementada con nodos propios.

    Precondición general: desapilar() y cima() requieren que la pila no esté vacía.
    Si se incumple se lanza IndexError.
    """

    def __init__(self):
        self._cima = None
        self._n = 0

    def apilar(self, x):
        """
        Añade x en la cima de la pila.
        Precondición: ninguna.
        Complejidad temporal: O(1). Mejor y peor caso coinciden: solo se reasignan referencias.
        """
        self._cima = NodoSimple(x, self._cima)
        self._n += 1

    def desapilar(self):
        """
        Elimina y devuelve el elemento de la cima.
        Precondición: la pila no está vacía.
        Error: IndexError si la pila está vacía.
        Complejidad temporal: O(1). Mejor y peor caso coinciden.
        """
        if self._cima is None:
            raise IndexError("desapilar: pila vacía")
        x = self._cima.dato
        self._cima = self._cima.sig
        self._n -= 1
        return x

    def cima(self):
        """
        Devuelve el elemento de la cima sin eliminarlo.
        Precondición: la pila no está vacía.
        Error: IndexError si la pila está vacía.
        Complejidad temporal: O(1). Mejor y peor caso coinciden.
        """
        if self._cima is None:
            raise IndexError("cima: pila vacía")
        return self._cima.dato

    def es_vacia(self):
        """
        Devuelve True si la pila no tiene elementos.
        Complejidad temporal: O(1).
        """
        return self._cima is None

    def __len__(self):
        """
        Devuelve el número de elementos.
        Complejidad temporal: O(1).
        """
        return self._n
