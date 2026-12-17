class NodoSimple:

    def __init__(self, dato, sig=None):  # nodo con dato y puntero al siguiente
        self.dato = dato
        self.sig = sig


class Pila:

    def __init__(self):  # pila LIFO enlazada con nodos propios
        self._cima = None
        self._n = 0

    def apilar(self, x):  # mete x en la cima
        self._cima = NodoSimple(x, self._cima)
        self._n += 1

    def desapilar(self):  # saca y devuelve la cima, lanza IndexError si esta vacia
        if self._cima is None:
            raise IndexError("desapilar: pila vacía")
        x = self._cima.dato
        self._cima = self._cima.sig
        self._n -= 1
        return x

    def cima(self):  # devuelve la cima sin sacarla, lanza IndexError si esta vacia
        if self._cima is None:
            raise IndexError("cima: pila vacía")
        return self._cima.dato

    def es_vacia(self):  # true si no hay ningun elemento
        return self._cima is None

    def __len__(self):  # numero de elementos
        return self._n


class Cola:

    def __init__(self):  # cola FIFO enlazada con nodos propios
        self._frente = None
        self._final = None
        self._n = 0

    def encolar(self, x):  # añade x al final
        nuevo = NodoSimple(x)
        if self._final is None:
            self._frente = nuevo
        else:
            self._final.sig = nuevo
        self._final = nuevo
        self._n += 1

    def desencolar(self):  # saca y devuelve el primero, lanza IndexError si esta vacia
        if self._frente is None:
            raise IndexError("desencolar: cola vacía")
        x = self._frente.dato
        self._frente = self._frente.sig
        if self._frente is None:
            self._final = None
        self._n -= 1
        return x

    def frente(self):  # devuelve el primero sin sacarlo, lanza IndexError si esta vacia
        if self._frente is None:
            raise IndexError("frente: cola vacía")
        return self._frente.dato

    def es_vacia(self):  # true si no hay ningun elemento
        return self._frente is None

    def __len__(self):  # numero de elementos
        return self._n


class Nodo:

    def __init__(self, dato, ant=None, sig=None):  # nodo doblemente enlazado
        self.dato = dato
        self.ant = ant
        self.sig = sig


class ListaDoble:

    def __init__(self):  # lista doblemente enlazada sin cabecera ni circular
        self.primero = None
        self.ultimo = None
        self.n = 0

    def insertar_final(self, dato):  # añade dato como ultimo nodo
        nuevo = Nodo(dato, self.ultimo, None)
        if self.ultimo is None:
            self.primero = nuevo
        else:
            self.ultimo.sig = nuevo
        self.ultimo = nuevo
        self.n += 1
        return nuevo

    def insertar_despues(self, nodo, dato):  # inserta dato justo detras de nodo
        if nodo is None:
            return self.insertar_final(dato)
        nuevo = Nodo(dato, nodo, nodo.sig)
        if nodo.sig is not None:
            nodo.sig.ant = nuevo
        else:
            self.ultimo = nuevo
        nodo.sig = nuevo
        self.n += 1
        return nuevo

    def eliminar(self, nodo):  # desconecta nodo de la lista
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

    def buscar(self, id_cancion):  # busca por id, devuelve el nodo o None
        actual = self.primero
        while actual is not None:
            if actual.dato.id == id_cancion:
                return actual
            actual = actual.sig
        return None

    def indice(self, nodo):  # posicion del nodo en la lista (0-based)
        pos = 0
        actual = self.primero
        while actual is not nodo:
            actual = actual.sig
            pos += 1
        return pos

    def insertar_en(self, pos, dato):  # inserta dato en la posicion pos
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

    def __len__(self):  # numero de nodos
        return self.n
