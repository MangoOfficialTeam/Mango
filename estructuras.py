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


class Cola:
    """
    TAD Cola enlazada (FIFO) implementada con nodos propios.

    Mantiene referencias al frente y al final para que encolar y desencolar
    sean O(1). Caso borde: al encolar en cola vacía, frente y final apuntan
    al mismo nodo; al desencolar el último, ambos pasan a None.

    Precondición general: desencolar() y frente() requieren que la cola no
    esté vacía. Si se incumple se lanza IndexError.
    """

    def __init__(self):
        self._frente = None
        self._final = None
        self._n = 0

    def encolar(self, x):
        """
        Añade x al final de la cola.
        Precondición: ninguna.
        Complejidad temporal: O(1). Mejor y peor caso coinciden: solo se reasignan referencias.
        """
        nuevo = NodoSimple(x)
        if self._final is None:
            # Cola vacía: frente y final son el mismo nodo.
            self._frente = nuevo
        else:
            self._final.sig = nuevo
        self._final = nuevo
        self._n += 1

    def desencolar(self):
        """
        Elimina y devuelve el elemento del frente.
        Precondición: la cola no está vacía.
        Error: IndexError si la cola está vacía.
        Complejidad temporal: O(1). Mejor y peor caso coinciden.
        """
        if self._frente is None:
            raise IndexError("desencolar: cola vacía")
        x = self._frente.dato
        self._frente = self._frente.sig
        if self._frente is None:
            # Era el último elemento: final también pasa a None.
            self._final = None
        self._n -= 1
        return x

    def frente(self):
        """
        Devuelve el elemento del frente sin eliminarlo.
        Precondición: la cola no está vacía.
        Error: IndexError si la cola está vacía.
        Complejidad temporal: O(1).
        """
        if self._frente is None:
            raise IndexError("frente: cola vacía")
        return self._frente.dato

    def es_vacia(self):
        """
        Devuelve True si la cola no tiene elementos.
        Complejidad temporal: O(1).
        """
        return self._frente is None

    def __len__(self):
        """
        Devuelve el número de elementos.
        Complejidad temporal: O(1).
        """
        return self._n
