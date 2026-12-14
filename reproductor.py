from estructuras import Pila, Cola, ListaDoble


class Reproductor:
    """
    Reproductor de música por consola.

    Estado:
        catalogo   -- list de Cancion ordenada por id (no cambia tras la carga).
        lista      -- ListaDoble de canciones que van a sonar.
        actual     -- Nodo de la lista que suena ahora mismo, o None.
        historial  -- Pila de Cancion; la más reciente en la cima (regla 2).
        deshacer   -- Pila de pares (Cancion, posicion_0based) de las eliminadas (regla 4).
        peticiones -- Cola de Cancion; orden de llegada (regla 6).
    """

    def __init__(self, catalogo):
        """
        Precondición: catalogo es una list de Cancion ordenada por id.
        """
        self.catalogo = catalogo
        self.lista = ListaDoble()
        self.actual = None
        self.historial = Pila()
        self.deshacer = Pila()
        self.peticiones = Cola()

    # ------------------------------------------------------------------
    # Punto de entrada principal
    # ------------------------------------------------------------------

    def ejecutar(self, linea):
        """
        Parsea una línea de comandos y delega en el método correspondiente.
        Líneas vacías se ignoran.
        Comando desconocido imprime el mensaje de error sin lanzar excepción.
        """
        linea = linea.strip()
        if not linea:
            return

        partes = linea.split(maxsplit=1)
        comando = partes[0]
        argumento = partes[1] if len(partes) > 1 else ""

        if comando == "AGREGAR":
            self._agregar(argumento)
        elif comando == "INSERTAR":
            self._insertar(argumento)
        elif comando == "MOSTRAR":
            self._mostrar()
        elif comando == "SIGUIENTE":
            self._siguiente()
        elif comando == "ANTERIOR":
            self._anterior()
        elif comando == "ELIMINAR":
            self._eliminar()
        elif comando == "DESHACER":
            self._deshacer()
        elif comando == "PEDIR":
            self._pedir(argumento)
        elif comando == "PROCESAR":
            self._procesar()
        elif comando == "IR_A":
            self._ir_a(argumento)
        elif comando == "BUSCAR_ARTISTA":
            self._buscar_artista(argumento)
        elif comando == "DURACION":
            self._duracion()
        elif comando == "ORDENAR":
            self._ordenar(argumento)
        elif comando == "INVERTIR":
            self._invertir()
        elif comando == "HISTORIAL":
            self._historial(argumento)
        else:
            print(f"Comando desconocido: {comando}")

    # ------------------------------------------------------------------
    # Helpers internos
    # ------------------------------------------------------------------

    def _suena(self, nodo):
        """
        Regla 2: el nodo pasa a ser actual, se apila en el historial y se anuncia.
        Precondición: nodo no es None.
        Complejidad temporal: O(1).
        """
        self.actual = nodo
        self.historial.apilar(nodo.dato)
        print(f"Sonando: {nodo.dato}")

    def _buscar_catalogo(self, id_cancion):
        """
        Búsqueda lineal en el catálogo por id. Devuelve la Cancion o None.
        TODO: reemplazar por busqueda_binaria_iter de dreya cuando se integre.
        Complejidad temporal: O(n).
        """
        for cancion in self.catalogo:
            if cancion.id == id_cancion:
                return cancion
        return None

    # ------------------------------------------------------------------
    # Comandos
    # ------------------------------------------------------------------

    def _agregar(self, id_cancion):
        """
        Añade la canción al final de la lista.
        Regla 1: si la lista estaba vacía, la canción pasa a ser actual sin apilarse.
        Complejidad temporal: O(n) por la búsqueda en catálogo.
        """
        if not id_cancion:
            print("Error: falta el id de la canción")
            return
        cancion = self._buscar_catalogo(id_cancion)
        if cancion is None:
            print(f"Error: {id_cancion} no existe en el catálogo")
            return
        lista_vacia = self.lista.n == 0
        nodo = self.lista.insertar_final(cancion)
        print(f"Añadida: {cancion}")
        # Regla 1: primera canción pasa a ser actual sin apilarse en el historial.
        if lista_vacia:
            self.actual = nodo

    def _insertar(self, id_cancion):
        """
        Inserta la canción justo después de la actual.
        Si la lista está vacía, la inserta como única y pasa a ser actual (regla 1).
        Complejidad temporal: O(n) por la búsqueda en catálogo.
        """
        if not id_cancion:
            print("Error: falta el id de la canción")
            return
        cancion = self._buscar_catalogo(id_cancion)
        if cancion is None:
            print(f"Error: {id_cancion} no existe en el catálogo")
            return
        lista_vacia = self.lista.n == 0
        nodo = self.lista.insertar_despues(self.actual, cancion)
        print(f"Insertada tras la actual: {cancion}")
        # Regla 1: primera canción pasa a ser actual sin apilarse en el historial.
        if lista_vacia:
            self.actual = nodo

    def _mostrar(self):
        """
        Muestra la lista numerada. '*' marca la actual, dos espacios el resto.
        Complejidad temporal: O(n).
        """
        if self.lista.n == 0:
            print("(lista vacía)")
            return
        print(f"Lista ({self.lista.n} canciones):")
        nodo = self.lista.primero
        pos = 1
        while nodo is not None:
            marca = "* " if nodo is self.actual else "  "
            print(f"{marca}{pos}. {nodo.dato}")
            nodo = nodo.sig
            pos += 1

    def _siguiente(self):
        """
        Avanza a la siguiente canción.
        Regla 3: si ya es la última, no mueve la actual ni apila en el historial.
        Complejidad temporal: O(1).
        """
        if self.actual is None:
            print("Lista vacía")
            return
        if self.actual.sig is not None:
            self._suena(self.actual.sig)
        else:
            # Regla 3: en el extremo no se apila.
            print(f"Fin de la lista. Sigue sonando: {self.actual.dato}")

    def _anterior(self):
        """
        Retrocede a la canción anterior.
        Regla 3: si ya es la primera, no mueve la actual ni apila en el historial.
        Complejidad temporal: O(1).
        """
        if self.actual is None:
            print("Lista vacía")
            return
        if self.actual.ant is not None:
            self._suena(self.actual.ant)
        else:
            # Regla 3: en el extremo no se apila.
            print(f"Inicio de la lista. Sigue sonando: {self.actual.dato}")

    def _eliminar(self):
        """
        Elimina la canción actual de la lista.
        Regla 4: guarda (cancion, posicion_0based) en deshacer ANTES de borrar.
        Nueva actual: siguiente → anterior → None.
        Complejidad temporal: O(n) por indice().
        """
        if self.actual is None:
            print("Lista vacía")
            return
        # Calcular posición 0-based antes de borrar.
        pos = self.lista.indice(self.actual)
        # Apilar en deshacer antes de modificar la lista.
        self.deshacer.apilar((self.actual.dato, pos))
        # Decidir nueva actual: siguiente, si no anterior, si no ninguna.
        nuevo = self.actual.sig if self.actual.sig is not None else self.actual.ant
        print(f"Eliminada: {self.actual.dato}")
        self.lista.eliminar(self.actual)
        if nuevo is not None:
            self._suena(nuevo)
        else:
            self.actual = None
            print("Lista vacía")

    def _deshacer(self):
        """
        Deshace la última eliminación reinsertando la canción en su posición original.
        Regla 5: si pos >= len(lista) inserta al final. No cambia actual salvo lista vacía.
        Posición guardada en 0-based, mensaje en 1-based (pos + 1).
        Complejidad temporal: O(n) por insertar_en().
        """
        if self.deshacer.es_vacia():
            print("Nada que deshacer")
            return
        cancion, pos = self.deshacer.desapilar()
        lista_vacia = self.lista.n == 0
        if pos >= self.lista.n:
            nodo = self.lista.insertar_final(cancion)
        else:
            nodo = self.lista.insertar_en(pos, cancion)
        print(f"Restaurada: {cancion} en posición {pos + 1}")
        # Regla 5: solo cambia actual si la lista estaba vacía.
        if lista_vacia:
            self.actual = nodo

    def _pedir(self, id_cancion):
        """
        Encola una petición si la canción existe en el catálogo.
        Regla 6: comprueba con búsqueda en catálogo antes de encolar.
        Complejidad temporal: O(n) por la búsqueda + O(1) por encolar.
        """
        if not id_cancion:
            print("Error: falta el id de la canción")
            return
        cancion = self._buscar_catalogo(id_cancion)
        if cancion is None:
            print(f"Error: {id_cancion} no existe en el catálogo")
            return
        self.peticiones.encolar(cancion)
        print(f"Petición registrada: {id_cancion} (en cola: {len(self.peticiones)})")

    def _procesar(self):
        """
        Vacía la cola de peticiones añadiendo cada canción al final de la lista.
        Regla 1: si la lista estaba vacía, la primera procesada pasa a ser actual.
        Complejidad temporal: O(k) siendo k el número de peticiones.
        """
        k = len(self.peticiones)
        primera = self.lista.n == 0
        while not self.peticiones.es_vacia():
            cancion = self.peticiones.desencolar()
            nodo = self.lista.insertar_final(cancion)
            # Regla 1: si la lista estaba vacía, la primera canción pasa a ser actual.
            if primera:
                self.actual = nodo
                primera = False
        print(f"Procesadas {k} peticiones")

    def _ir_a(self, id_cancion):
        """
        Búsqueda secuencial en la lista. Salta a la primera aparición del id.
        Regla 7: se permiten canciones repetidas; IR_A va a la primera.
        Complejidad temporal: O(n).
        """
        if not id_cancion:
            print("Error: falta el id de la canción")
            return
        nodo = self.lista.buscar(id_cancion)
        if nodo is None:
            print(f"{id_cancion} no está en la lista")
        else:
            self._suena(nodo)

    def _buscar_artista(self, nombre):
        """
        Búsqueda secuencial en la lista por artista.
        Muestra los ids de las canciones cuyo artista coincide exactamente.
        Complejidad temporal: O(n).
        """
        if not nombre:
            print("Error: falta el nombre del artista")
            return
        ids = []
        nodo = self.lista.primero
        while nodo is not None:
            if nodo.dato.artista == nombre:
                ids.append(nodo.dato.id)
            nodo = nodo.sig
        if ids:
            print(f"Canciones de {nombre}: {', '.join(ids)}")
        else:
            print(f"No hay canciones de {nombre} en la lista")

    def _duracion(self):
        """
        Calcula la duración total de la lista de forma recursiva (delegado a Marcos).
        Complejidad temporal: O(n).
        """
        total = 0
        nodo = self.lista.primero
        while nodo is not None:
            total += nodo.dato.duracion
            nodo = nodo.sig
        n = self.lista.n
        from cancion import Cancion
        # Reutilizamos el formateador de Cancion para la duración total.
        horas = total // 3600
        minutos = (total % 3600) // 60
        segundos = total % 60
        if horas > 0:
            fmt = f"{horas}:{minutos:02d}:{segundos:02d}"
        else:
            fmt = f"{minutos}:{segundos:02d}"
        print(f"Duración total: {fmt} ({n} canciones)")

    def _ordenar(self, argumentos):
        """
        Ordena la lista por campo (titulo/artista/duracion) con el algoritmo indicado.
        La actual sigue siendo el mismo nodo tras la ordenación.
        Delegado a algoritmos de Marcos cuando se integre su rama.
        Complejidad temporal: O(n log n) MERGE, O(n²) INSERCION.
        """
        partes = argumentos.split()
        if len(partes) < 2:
            print("Error: uso ORDENAR <campo> <MERGE|INSERCION>")
            return
        campo, algoritmo = partes[0], partes[1]
        # Ordenar reenlazando nodos (nunca volcar a array).
        self._ordenar_lista(campo, algoritmo)
        print(f"Lista ordenada por {campo} ({algoritmo})")

    def _ordenar_lista(self, campo, algoritmo):
        """
        Ordena self.lista reenlazando nodos según campo y algoritmo.
        Mantiene self.actual apuntando al mismo nodo.
        """
        if self.lista.n <= 1:
            return

        def clave(cancion):
            if campo == "titulo":
                return cancion.titulo
            elif campo == "artista":
                return cancion.artista
            else:
                return cancion.duracion

        if algoritmo == "MERGE":
            self.lista.primero = self._merge_sort(self.lista.primero, clave)
        else:
            self._insercion_sort(clave)

        # Reparar punteros ant y recalcular ultimo.
        nodo = self.lista.primero
        nodo.ant = None
        while nodo.sig is not None:
            nodo.sig.ant = nodo
            nodo = nodo.sig
        self.lista.ultimo = nodo

    def _merge_sort(self, cabeza, clave):
        """Merge sort sobre la lista enlazada. Devuelve la nueva cabeza."""
        if cabeza is None or cabeza.sig is None:
            return cabeza
        mitad = self._partir(cabeza)
        siguiente_mitad = mitad.sig
        mitad.sig = None
        izq = self._merge_sort(cabeza, clave)
        der = self._merge_sort(siguiente_mitad, clave)
        return self._mezclar(izq, der, clave)

    def _partir(self, cabeza):
        """Devuelve el nodo del punto medio para merge sort."""
        lento = cabeza
        rapido = cabeza.sig
        while rapido is not None and rapido.sig is not None:
            lento = lento.sig
            rapido = rapido.sig.sig
        return lento

    def _mezclar(self, izq, der, clave):
        """Mezcla dos sublistas ordenadas."""
        from estructuras import Nodo
        centinela = Nodo(None)
        actual = centinela
        while izq is not None and der is not None:
            if clave(izq.dato) <= clave(der.dato):
                actual.sig = izq
                izq = izq.sig
            else:
                actual.sig = der
                der = der.sig
            actual = actual.sig
        actual.sig = izq if izq is not None else der
        return centinela.sig

    def _insercion_sort(self, clave):
        """Insertion sort reenlazando nodos. Construye la lista ordenada desde cero."""
        if self.lista.primero is None:
            return
        ordenado = None
        actual = self.lista.primero
        while actual is not None:
            siguiente = actual.sig
            actual.sig = None
            # Insertar actual en su posición dentro de ordenado.
            if ordenado is None or clave(actual.dato) < clave(ordenado.dato):
                actual.sig = ordenado
                ordenado = actual
            else:
                pos = ordenado
                while pos.sig is not None and clave(pos.sig.dato) <= clave(actual.dato):
                    pos = pos.sig
                actual.sig = pos.sig
                pos.sig = actual
            actual = siguiente
        self.lista.primero = ordenado

    def _invertir(self):
        """
        Invierte el orden de la lista reenlazando nodos.
        La actual sigue siendo el mismo nodo.
        Delegado a algoritmo recursivo de Marcos cuando se integre.
        Complejidad temporal: O(n).
        """
        nodo = self.lista.primero
        while nodo is not None:
            nodo.ant, nodo.sig = nodo.sig, nodo.ant
            nodo = nodo.ant
        self.lista.primero, self.lista.ultimo = self.lista.ultimo, self.lista.primero
        print("Lista invertida")

    def _historial(self, n_str):
        """
        Muestra las últimas n canciones del historial sin destruirlo.
        Regla 9: usa una pila auxiliar para restaurar el historial al terminar.
        Si n es mayor que el historial, muestra todas.
        Complejidad temporal: O(n).
        """
        try:
            n = int(n_str)
        except (ValueError, TypeError):
            n = len(self.historial)

        aux = Pila()
        canciones = []
        # Sacar hasta n canciones del historial al auxiliar.
        while not self.historial.es_vacia() and len(canciones) < n:
            c = self.historial.desapilar()
            canciones.append(c)
            aux.apilar(c)
        # Restaurar el historial vaciando el auxiliar.
        while not aux.es_vacia():
            self.historial.apilar(aux.desapilar())

        ids = ", ".join(c.id for c in canciones)
        print(f"Historial (últimas {len(canciones)}): {ids}")
