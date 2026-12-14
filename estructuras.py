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


# ---------------------------------------------------------------------------
# Lista doblemente enlazada
# ---------------------------------------------------------------------------

class Nodo:
    """Nodo de la lista doblemente enlazada."""

    def __init__(self, dato, ant=None, sig=None):
        self.dato = dato
        self.ant = ant
        self.sig = sig


class ListaDoble:
    """
    Lista doblemente enlazada sin cabecera y sin circular.

    Atributos:
        primero -- primer Nodo de la lista, o None si está vacía.
        ultimo  -- último Nodo de la lista, o None si está vacía.
        n       -- número de nodos.
    """

    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.n = 0

    # ------------------------------------------------------------------
    # Operaciones O(1)
    # ------------------------------------------------------------------

    def insertar_final(self, dato):
        """
        Inserta dato como último nodo.
        Complejidad temporal: O(1). Mejor y peor caso coinciden.
        """
        nuevo = Nodo(dato, self.ultimo, None)
        if self.ultimo is None:
            self.primero = nuevo
        else:
            self.ultimo.sig = nuevo
        self.ultimo = nuevo
        self.n += 1
        return nuevo

    def insertar_despues(self, nodo, dato):
        """
        Inserta dato justo después de nodo.
        Si nodo es None (lista vacía) inserta como único elemento.
        Complejidad temporal: O(1). Mejor y peor caso coinciden.
        """
        if nodo is None:
            return self.insertar_final(dato)
        nuevo = Nodo(dato, nodo, nodo.sig)
        if nodo.sig is not None:
            nodo.sig.ant = nuevo
        else:
            # nodo era el último
            self.ultimo = nuevo
        nodo.sig = nuevo
        self.n += 1
        return nuevo

    def eliminar(self, nodo):
        """
        Elimina nodo de la lista.
        Precondición: nodo pertenece a esta lista.
        Complejidad temporal: O(1). Mejor y peor caso coinciden.
        """
        if nodo.ant is not None:
            nodo.ant.sig = nodo.sig
        else:
            self.primero = nodo.sig
        if nodo.sig is not None:
            nodo.sig.ant = nodo.ant
        else:
            self.ultimo = nodo.ant
        nodo.ant = None
        nodo.sig = None
        self.n -= 1

    # ------------------------------------------------------------------
    # Operaciones O(n)
    # ------------------------------------------------------------------

    def buscar(self, id_cancion):
        """
        Búsqueda secuencial por id. Devuelve el primer Nodo con ese id, o None.
        Complejidad temporal: O(n). Mejor caso O(1), peor caso O(n).
        """
        actual = self.primero
        while actual is not None:
            if actual.dato.id == id_cancion:
                return actual
            actual = actual.sig
        return None

    def indice(self, nodo):
        """
        Devuelve la posición 0-based de nodo en la lista.
        Precondición: nodo pertenece a esta lista.
        Complejidad temporal: O(n).
        """
        pos = 0
        actual = self.primero
        while actual is not nodo:
            actual = actual.sig
            pos += 1
        return pos

    def insertar_en(self, pos, dato):
        """
        Inserta dato en la posición pos (0-based).
        Si pos >= n inserta al final.
        Complejidad temporal: O(n).
        """
        if pos <= 0 or self.primero is None:
            nuevo = Nodo(dato, None, self.primero)
            if self.primero is not None:
                self.primero.ant = nuevo
            else:
                self.ultimo = nuevo
            self.primero = nuevo
            self.n += 1
            return nuevo
        actual = self.primero
        for _ in range(pos - 1):
            if actual.sig is None:
                break
            actual = actual.sig
        return self.insertar_despues(actual, dato)

    def __len__(self):
        """Complejidad temporal: O(1)."""
        return self.n
