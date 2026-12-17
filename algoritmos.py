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


# --- búsquedas y ordenación en el catálogo (list de Python ordenado por id) ---

def ordenar_insercion_array(v, clave=lambda x: x):
    """Insertion sort estable sobre lista Python (F1). O(n^2)."""
    for i in range(1, len(v)):
        actual = v[i]
        j = i - 1
        while j >= 0 and clave(v[j]) > clave(actual):
            v[j + 1] = v[j]
            j -= 1
        v[j + 1] = actual


def busqueda_binaria_iter(v, id_cancion):
    """Búsqueda binaria iterativa en el catálogo ordenado por id (E2). O(log m)."""
    izq, der = 0, len(v) - 1
    while izq <= der:
        mid = (izq + der) // 2
        if v[mid].id == id_cancion:
            return v[mid]
        elif v[mid].id < id_cancion:
            izq = mid + 1
        else:
            der = mid - 1
    return None


def busqueda_secuencial(catalogo, id_cancion):
    """Búsqueda secuencial en el catálogo (E3), solo para compararla con la binaria.
    Devuelve la canción o None. Mejor caso O(1), peor O(m).
    """
    for i in range(len(catalogo)):
        if catalogo[i].id == id_cancion:
            return catalogo[i]
    return None                                 # lo ha recorrido entero sin encontrarlo
