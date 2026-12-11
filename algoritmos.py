# algoritmos.py — Algoritmos de ordenación y búsqueda sobre listas y catálogos


def _desconectar(lista, nodo):
    """Quita nodo de su posición actual sin borrar sus punteros.
    Uso interno de ordenar_insercion.
    """
    if nodo.ant is not None:
        nodo.ant.sig = nodo.sig
    else:
        lista.primero = nodo.sig
    if nodo.sig is not None:
        nodo.sig.ant = nodo.ant
    else:
        lista.ultimo = nodo.ant


def _insertar_despues_nodo(lista, pos, nodo):
    """Inserta nodo ya existente justo después de pos (o al principio si pos is None).
    Uso interno de ordenar_insercion.
    """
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
    """Ordena lista (ListaDoble) en su lugar usando inserción directa.

    Recorre la lista de izquierda a derecha. Para cada nodo, si no está
    en su posición correcta, se desvincula y se reinserta donde le toca
    dentro de la parte ya ordenada.

    Los nodos se mueven cambiando sus punteros, nunca se intercambian datos.
    La ordenación es estable: elementos con la misma clave conservan su
    orden relativo original.

    Argumentos:
        lista -- ListaDoble cuyos nodos se van a reordenar
        clave -- función que extrae el valor de comparación de cada dato
                 (por defecto usa el dato mismo)

    Complejidad temporal: O(n^2) en el caso peor y medio, O(n) si ya ordenada.
    Complejidad espacial: O(1). No se crean nodos adicionales.
    """
    if lista.es_vacia():
        return

    actual = lista.primero.sig   # el primer nodo ya está "ordenado"
    while actual is not None:
        siguiente = actual.sig   # avanzar antes de mover actual

        valor_actual = clave(actual.dato)
        # Buscar hacia atrás el primer nodo cuyo valor no supere al de actual.
        pos = actual.ant
        while pos is not None and clave(pos.dato) > valor_actual:
            pos = pos.ant

        if pos is not actual.ant:
            # actual debe moverse: lo desconectamos y lo reinsertamos.
            _desconectar(lista, actual)
            _insertar_despues_nodo(lista, pos, actual)

        actual = siguiente


def busqueda_binaria(lista, clave_objetivo, clave=lambda x: x):
    """Busca en lista (ListaDoble ordenada) el nodo cuya clave == clave_objetivo.

    Implementa búsqueda binaria iterativa usando dos índices (izq y der)
    y recorriendo la lista hasta el nodo del medio en cada iteración.

    Precondición: lista está ordenada en orden creciente según clave.
    Devuelve el nodo encontrado o None si no existe.

    Complejidad temporal: O(n) — la lista enlazada no tiene acceso aleatorio,
    pero el número de comparaciones es O(log n) si se pudiera saltar al medio;
    el recorrido real es O(n) en el peor caso.
    """
    izq = 0
    der = len(lista) - 1

    while izq <= der:
        mid = (izq + der) // 2

        # Avanzar hasta el nodo en posición mid.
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
