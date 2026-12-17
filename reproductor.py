from estructuras import Pila, Cola, ListaDoble


class Reproductor:

    def __init__(self, catalogo):  # arranca el reproductor con el catalogo dado
        self.catalogo = catalogo
        self.lista = ListaDoble()
        self.actual = None
        self.historial = Pila()
        self.deshacer = Pila()
        self.peticiones = Cola()

    def ejecutar(self, linea):  # lee el comando y llama al metodo que toca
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

    def _suena(self, nodo):  # cambia la actual, la apila en el historial y la anuncia
        self.actual = nodo
        self.historial.apilar(nodo.dato)
        print(f"Sonando: {nodo.dato}")

    def _buscar_catalogo(self, id_cancion):  # busca una cancion en el catalogo por id
        for cancion in self.catalogo:
            if cancion.id == id_cancion:
                return cancion
        return None

    def _agregar(self, id_cancion):  # añade la cancion al final, si la lista estaba vacia pasa a ser actual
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
        if lista_vacia:
            self.actual = nodo

    def _insertar(self, id_cancion):  # inserta la cancion justo despues de la actual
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
        if lista_vacia:
            self.actual = nodo

    def _mostrar(self):  # lista todas las canciones numeradas, con asterisco en la actual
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

    def _siguiente(self):  # avanza una posicion, si es la ultima avisa sin moverse
        if self.actual is None:
            print("Lista vacía")
            return
        if self.actual.sig is not None:
            self._suena(self.actual.sig)
        else:
            print(f"Fin de la lista. Sigue sonando: {self.actual.dato}")

    def _anterior(self):  # retrocede una posicion, si es la primera avisa sin moverse
        if self.actual is None:
            print("Lista vacía")
            return
        if self.actual.ant is not None:
            self._suena(self.actual.ant)
        else:
            print(f"Inicio de la lista. Sigue sonando: {self.actual.dato}")

    def _eliminar(self):  # borra la actual y guarda su posicion para poder deshacer
        if self.actual is None:
            print("Lista vacía")
            return
        pos = self.lista.indice(self.actual)
        self.deshacer.apilar((self.actual.dato, pos))
        nuevo = self.actual.sig if self.actual.sig is not None else self.actual.ant
        print(f"Eliminada: {self.actual.dato}")
        self.lista.eliminar(self.actual)
        if nuevo is not None:
            self._suena(nuevo)
        else:
            self.actual = None
            print("Lista vacía")

    def _deshacer(self):  # vuelve a meter la ultima cancion borrada en su sitio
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
        if lista_vacia:
            self.actual = nodo

    def _pedir(self, id_cancion):  # encola la cancion si existe en el catalogo
        if not id_cancion:
            print("Error: falta el id de la canción")
            return
        cancion = self._buscar_catalogo(id_cancion)
        if cancion is None:
            print(f"Error: {id_cancion} no existe en el catálogo")
            return
        self.peticiones.encolar(cancion)
        print(f"Petición registrada: {id_cancion} (en cola: {len(self.peticiones)})")

    def _procesar(self):  # vacia la cola añadiendo cada cancion a la lista
        k = len(self.peticiones)
        primera = self.lista.n == 0
        while not self.peticiones.es_vacia():
            cancion = self.peticiones.desencolar()
            nodo = self.lista.insertar_final(cancion)
            if primera:
                self.actual = nodo
                primera = False
        print(f"Procesadas {k} peticiones")

    def _ir_a(self, id_cancion):  # salta a la primera aparicion del id en la lista
        if not id_cancion:
            print("Error: falta el id de la canción")
            return
        nodo = self.lista.buscar(id_cancion)
        if nodo is None:
            print(f"{id_cancion} no está en la lista")
        else:
            self._suena(nodo)

    def _buscar_artista(self, nombre):  # muestra los ids de las canciones del artista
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

    def _duracion(self):  # calcula y muestra la duracion total de la lista
        total = 0
        nodo = self.lista.primero
        while nodo is not None:
            total += nodo.dato.duracion
            nodo = nodo.sig
        n = self.lista.n
        from cancion import Cancion
        horas = total // 3600
        minutos = (total % 3600) // 60
        segundos = total % 60
        if horas > 0:
            fmt = f"{horas}:{minutos:02d}:{segundos:02d}"
        else:
            fmt = f"{minutos}:{segundos:02d}"
        print(f"Duración total: {fmt} ({n} canciones)")

    def _ordenar(self, argumentos):  # ordena por campo con merge sort o insercion
        partes = argumentos.split()
        if len(partes) < 2:
            print("Error: uso ORDENAR <campo> <MERGE|INSERCION>")
            return
        campo, algoritmo = partes[0], partes[1]
        # Ordenar reenlazando nodos (nunca volcar a array).
        self._ordenar_lista(campo, algoritmo)
        print(f"Lista ordenada por {campo} ({algoritmo})")

    def _ordenar_lista(self, campo, algoritmo):  # reordena los nodos segun campo y algoritmo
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

        nodo = self.lista.primero
        nodo.ant = None
        while nodo.sig is not None:
            nodo.sig.ant = nodo
            nodo = nodo.sig
        self.lista.ultimo = nodo

    def _merge_sort(self, cabeza, clave):  # merge sort sobre la lista enlazada
        if cabeza is None or cabeza.sig is None:
            return cabeza
        mitad = self._partir(cabeza)
        siguiente_mitad = mitad.sig
        mitad.sig = None
        izq = self._merge_sort(cabeza, clave)
        der = self._merge_sort(siguiente_mitad, clave)
        return self._mezclar(izq, der, clave)

    def _partir(self, cabeza):  # encuentra el nodo del punto medio
        lento = cabeza
        rapido = cabeza.sig
        while rapido is not None and rapido.sig is not None:
            lento = lento.sig
            rapido = rapido.sig.sig
        return lento

    def _mezclar(self, izq, der, clave):  # une dos sublistas ordenadas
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

    def _insercion_sort(self, clave):  # insertion sort construyendo la lista ordenada desde cero
        if self.lista.primero is None:
            return
        ordenado = None
        actual = self.lista.primero
        while actual is not None:
            siguiente = actual.sig
            actual.sig = None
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

    def _invertir(self):  # invierte el orden de la lista reenlazando nodos
        nodo = self.lista.primero
        while nodo is not None:
            nodo.ant, nodo.sig = nodo.sig, nodo.ant
            nodo = nodo.ant
        self.lista.primero, self.lista.ultimo = self.lista.ultimo, self.lista.primero
        print("Lista invertida")

    def _historial(self, n_str):  # muestra las ultimas n canciones sin destruir la pila
        try:
            n = int(n_str)
        except (ValueError, TypeError):
            n = len(self.historial)

        aux = Pila()
        canciones = []
        while not self.historial.es_vacia() and len(canciones) < n:
            c = self.historial.desapilar()
            canciones.append(c)
            aux.apilar(c)
        while not aux.es_vacia():
            self.historial.apilar(aux.desapilar())

        ids = ", ".join(c.id for c in canciones)
        print(f"Historial (últimas {len(canciones)}): {ids}")
