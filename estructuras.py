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
