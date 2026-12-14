from estructuras import Pila, Cola


class Reproductor:
    """
    Reproductor de música por consola.

    Estado:
        catalogo   -- list de Cancion ordenada por id (no cambia tras la carga).
        lista      -- ListaDoble de canciones que van a sonar (pendiente de integrar con Marcos).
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
        self.lista = None   # TODO: sustituir por ListaDoble() cuando se integre la rama de Marcos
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

    # ------------------------------------------------------------------
    # Comandos (stubs — se implementan en commits sucesivos)
    # ------------------------------------------------------------------

    def _agregar(self, id_cancion):
        pass

    def _insertar(self, id_cancion):
        pass

    def _mostrar(self):
        pass

    def _siguiente(self):
        pass

    def _anterior(self):
        pass

    def _eliminar(self):
        pass

    def _deshacer(self):
        pass

    def _pedir(self, id_cancion):
        pass

    def _procesar(self):
        pass

    def _ir_a(self, id_cancion):
        pass

    def _buscar_artista(self, nombre):
        pass

    def _duracion(self):
        pass

    def _ordenar(self, argumentos):
        pass

    def _invertir(self):
        pass

    def _historial(self, n_str):
        pass
