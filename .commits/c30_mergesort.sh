#!/bin/bash
# Commit 30 — 12:10 — mergesort recursivo (D5) + helper insertar_final_nodo
set -e
cd /home/marcos/proyectos/Mango-PEL

# estructuras.py completo con insertar_final_nodo añadido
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
        """Crea un Nodo nuevo con dato y lo añade al final. O(1)."""
        nuevo = Nodo(dato)
        return self.insertar_final_nodo(nuevo)

    def insertar_final_nodo(self, nodo):
        """Añade un Nodo ya existente al final. O(1). Uso interno (mergesort)."""
        nodo.ant = self.ultimo
        nodo.sig = None
        if self.ultimo is None:
            self.primero = nodo
        else:
            self.ultimo.sig = nodo
        self.ultimo = nodo
        self.n += 1
        return nodo

    def insertar_despues(self, nodo, dato):
        """Inserta dato después de nodo. O(1)."""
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
        """Elimina nodo. O(1)."""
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
        """Inserta en posición i (0-indexado). O(i)."""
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
        """Posición 0-indexado de nodo. O(n)."""
        actual = self.primero
        pos = 0
        while actual is not None:
            if actual is nodo:
                return pos
            actual = actual.sig
            pos += 1
        raise ValueError("el nodo no pertenece a esta lista")

    def buscar(self, dato):
        """Primer nodo con dato == dato, o None. O(n)."""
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
        """Invierte el orden de los nodos en su lugar (D3). O(n)."""
        if _inicio:
            if self.es_vacia():
                return
            nuevo_primero = self.ultimo
            self._invertir_rec(self.primero)
            self.primero = nuevo_primero
            actual = self.primero
            while actual.sig is not None:
                actual = actual.sig
            self.ultimo = actual

    def _invertir_rec(self, nodo):
        """Auxiliar recursivo de invertir."""
        if nodo is None:
            return
        self._invertir_rec(nodo.sig)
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

# algoritmos.py completo con mergesort añadido
cat > algoritmos.py << 'PYFILE'
# algoritmos.py — Algoritmos de ordenación y búsqueda sobre listas y catálogos


def _desconectar(lista, nodo):
    """Quita nodo de su posición sin borrar sus punteros. Uso interno."""
    if nodo.ant is not None:
        nodo.ant.sig = nodo.sig
    else:
        lista.primero = nodo.sig
    if nodo.sig is not None:
        nodo.sig.ant = nodo.ant
    else:
        lista.ultimo = nodo.ant


def _insertar_despues_nodo(lista, pos, nodo):
    """Reenlaza nodo ya existente después de pos (o al principio si None). Uso interno."""
    if pos is None:
        nodo.ant = None
        nodo.sig = lista.primero
        if lista.primero is not None:
            lista.primero.ant = nodo
        else:
            lista.ultimo = nodo
        lista.primero = nodo
    else:
        nodo.ant = pos
        nodo.sig = pos.sig
        if pos.sig is not None:
            pos.sig.ant = nodo
        else:
            lista.ultimo = nodo
        pos.sig = nodo


def ordenar_insercion(lista, clave=lambda x: x):
    """Ordena lista (ListaDoble) usando inserción directa. Estable. O(n^2)."""
    if lista.es_vacia():
        return
    actual = lista.primero.sig
    while actual is not None:
        siguiente = actual.sig
        valor_actual = clave(actual.dato)
        pos = actual.ant
        while pos is not None and clave(pos.dato) > valor_actual:
            pos = pos.ant
        if pos is not actual.ant:
            _desconectar(lista, actual)
            _insertar_despues_nodo(lista, pos, actual)
        actual = siguiente


def busqueda_binaria(lista, clave_objetivo, clave=lambda x: x):
    """Búsqueda binaria iterativa en lista (ListaDoble ordenada). O(n)."""
    izq = 0
    der = len(lista) - 1
    while izq <= der:
        mid = (izq + der) // 2
        nodo_mid = lista.primero
        for _ in range(mid):
            nodo_mid = nodo_mid.sig
        valor_mid = clave(nodo_mid.dato)
        if valor_mid == clave_objetivo:
            return nodo_mid
        elif valor_mid < clave_objetivo:
            izq = mid + 1
        else:
            der = mid - 1
    return None


def busqueda_binaria_rec(lista, clave_objetivo, clave=lambda x: x,
                         izq=None, der=None, _inicio=True):
    """Búsqueda binaria recursiva en lista (ListaDoble ordenada) (D4)."""
    if _inicio:
        izq = 0
        der = len(lista) - 1
    if izq > der:
        return None
    mid = (izq + der) // 2
    nodo_mid = lista.primero
    for _ in range(mid):
        nodo_mid = nodo_mid.sig
    valor_mid = clave(nodo_mid.dato)
    if valor_mid == clave_objetivo:
        return nodo_mid
    elif valor_mid < clave_objetivo:
        return busqueda_binaria_rec(lista, clave_objetivo, clave,
                                    mid + 1, der, _inicio=False)
    else:
        return busqueda_binaria_rec(lista, clave_objetivo, clave,
                                    izq, mid - 1, _inicio=False)


# ---------------------------------------------------------------------------
# D5 — Mergesort recursivo sobre ListaDoble
# ---------------------------------------------------------------------------

def _partir_lista(lista):
    """Divide lista en dos mitades con tortuga/liebre.
    Devuelve (izq, der) como dos ListaDoble nuevas que reutilizan los nodos.
    """
    from estructuras import ListaDoble

    if lista.es_vacia() or len(lista) == 1:
        return lista, ListaDoble()

    tortuga = lista.primero
    liebre = lista.primero
    while liebre.sig is not None and liebre.sig.sig is not None:
        tortuga = tortuga.sig
        liebre = liebre.sig.sig

    # Cortar entre tortuga y tortuga.sig
    punto_corte = tortuga.sig
    tortuga.sig = None
    if punto_corte is not None:
        punto_corte.ant = None

    izq = ListaDoble()
    izq.primero = lista.primero
    izq.ultimo = tortuga
    izq.n = 0
    nodo = izq.primero
    while nodo is not None:
        izq.n += 1
        nodo = nodo.sig

    der = ListaDoble()
    der.primero = punto_corte
    der.ultimo = lista.ultimo
    der.n = lista.n - izq.n

    return izq, der


def _mezclar(izq, der, clave):
    """Mezcla dos ListaDoble ordenadas en una nueva lista ordenada.
    Reutiliza los nodos; devuelve una nueva ListaDoble.
    """
    from estructuras import ListaDoble

    resultado = ListaDoble()
    n_izq = izq.primero
    n_der = der.primero

    while n_izq is not None and n_der is not None:
        if clave(n_izq.dato) <= clave(n_der.dato):
            siguiente = n_izq.sig
            n_izq.ant = None
            n_izq.sig = None
            resultado.insertar_final_nodo(n_izq)
            n_izq = siguiente
        else:
            siguiente = n_der.sig
            n_der.ant = None
            n_der.sig = None
            resultado.insertar_final_nodo(n_der)
            n_der = siguiente

    resto = n_izq if n_izq is not None else n_der
    while resto is not None:
        siguiente = resto.sig
        resto.ant = None
        resto.sig = None
        resultado.insertar_final_nodo(resto)
        resto = siguiente

    return resultado


def mergesort(lista, clave=lambda x: x):
    """Ordena lista (ListaDoble) con mergesort recursivo (D5). O(n log n).

    D5-b: vacía o 1 elemento → ya ordenada.
    D5-r: partir → mergesort(izq) → mergesort(der) → mezclar.

    Estable y reorganiza nodos sin crear nodos nuevos.
    """
    if lista.es_vacia() or len(lista) == 1:
        return

    izq, der = _partir_lista(lista)
    mergesort(izq, clave)
    mergesort(der, clave)
    mezclada = _mezclar(izq, der, clave)

    lista.primero = mezclada.primero
    lista.ultimo = mezclada.ultimo
    lista.n = mezclada.n
PYFILE

python3 -m unittest discover -s pruebas -q
git add algoritmos.py estructuras.py
git commit -m "Añade mergesort recursivo (D5) e insertar_final_nodo helper"
git push
echo "✓ Commit 30 hecho"
