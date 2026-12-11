#!/bin/bash
# Commit 32 — 13:45 — reproductor.py: clase Reproductor + AGREGAR + MOSTRAR
set -e
cd /home/marcos/proyectos/Mango-PEL

cat > reproductor.py << 'PYFILE'
# reproductor.py — Lógica del reproductor ListaSonora

from estructuras import ListaDoble, Pila, Cola
from catalogo import buscar_cancion


class Reproductor:
    """Gestiona la lista de reproducción y procesa los comandos del reproductor.

    Atributos:
        catalogo  -- lista Python de Cancion ordenada por id
        lista     -- ListaDoble con las canciones en reproducción
        actual    -- Nodo de la canción que está sonando (None si lista vacía)
        _deshacer -- Pila de (Cancion, pos_0idx) para deshacer eliminaciones
        _historial-- Pila de Cancion con el historial de reproducción
        _cola     -- Cola de peticiones pendientes (Cancion)
    """

    def __init__(self, catalogo):
        self.catalogo = catalogo
        self.lista = ListaDoble()
        self.actual = None
        self._deshacer = Pila()
        self._historial = Pila()
        self._cola = Cola()

    # ------------------------------------------------------------------
    # Helpers internos
    # ------------------------------------------------------------------

    def _fmt_cancion(self, cancion):
        return str(cancion)

    def _indice_actual(self):
        """Posición 0-indexada del nodo actual en la lista."""
        if self.actual is None:
            return -1
        return self.lista.indice(self.actual)

    # ------------------------------------------------------------------
    # Comandos
    # ------------------------------------------------------------------

    def cmd_agregar(self, id_cancion):
        """AGREGAR id — añade la canción al final; si la lista estaba vacía, pasa a ser actual."""
        cancion = buscar_cancion(self.catalogo, id_cancion)
        if cancion is None:
            print(f"Error: {id_cancion} no existe en el catálogo")
            return
        nodo = self.lista.insertar_final(cancion)
        if self.actual is None:
            self.actual = nodo
        print(f"Añadida: {cancion}")

    def cmd_mostrar(self):
        """MOSTRAR — imprime la lista numerada marcando la canción actual con *."""
        n = len(self.lista)
        print(f"Lista ({n} canciones):")
        nodo = self.lista.primero
        pos = 1
        while nodo is not None:
            marca = "*" if nodo is self.actual else " "
            print(f"{marca} {pos}. {nodo.dato}")
            nodo = nodo.sig
            pos += 1

    def cmd_siguiente(self):
        """SIGUIENTE — avanza a la siguiente canción."""
        if self.actual is None:
            print("Lista vacía")
            return
        if self.actual.sig is None:
            print(f"Fin de la lista. Sigue sonando: {self.actual.dato}")
        else:
            self.actual = self.actual.sig
            self._historial.push(self.actual.dato)
            print(f"Sonando: {self.actual.dato}")

    def cmd_anterior(self):
        """ANTERIOR — retrocede a la canción anterior."""
        if self.actual is None:
            print("Lista vacía")
            return
        if self.actual.ant is None:
            print(f"Ya estás en la primera canción. Sonando: {self.actual.dato}")
        else:
            self.actual = self.actual.ant
            self._historial.push(self.actual.dato)
            print(f"Sonando: {self.actual.dato}")

    def cmd_insertar(self, id_cancion):
        """INSERTAR id — inserta la canción justo después de la actual."""
        cancion = buscar_cancion(self.catalogo, id_cancion)
        if cancion is None:
            print(f"Error: {id_cancion} no existe en el catálogo")
            return
        if self.actual is None:
            nodo = self.lista.insertar_final(cancion)
            self.actual = nodo
        else:
            self.lista.insertar_despues(self.actual, cancion)
        print(f"Insertada tras la actual: {cancion}")

    def cmd_eliminar(self):
        """ELIMINAR — elimina la canción actual; avanza a la siguiente (o retrocede si es la última)."""
        if self.actual is None:
            print("Lista vacía, nada que eliminar")
            return
        cancion = self.actual.dato
        pos_0idx = self._indice_actual()

        # Determinar nuevo actual antes de eliminar
        if self.actual.sig is not None:
            nuevo_actual = self.actual.sig
        elif self.actual.ant is not None:
            nuevo_actual = self.actual.ant
            pos_0idx = pos_0idx  # posición de reinserción si se deshace
        else:
            nuevo_actual = None

        self._deshacer.push((cancion, pos_0idx))
        self.lista.eliminar(self.actual)
        self.actual = nuevo_actual
        print(f"Eliminada: {cancion}")
        if self.actual is not None:
            self._historial.push(self.actual.dato)
            print(f"Sonando: {self.actual.dato}")

    def cmd_deshacer(self):
        """DESHACER — restaura la última canción eliminada en su posición original."""
        if self._deshacer.es_vacia():
            print("Nada que deshacer")
            return
        cancion, pos_0idx = self._deshacer.pop()
        self.lista.insertar_en(pos_0idx, cancion)
        pos_1idx = pos_0idx + 1
        print(f"Restaurada: {cancion} en posición {pos_1idx}")

    def cmd_pedir(self, id_cancion):
        """PEDIR id — encola una petición de canción."""
        cancion = buscar_cancion(self.catalogo, id_cancion)
        if cancion is None:
            print(f"Error: {id_cancion} no existe en el catálogo")
            return
        self._cola.encolar(cancion)
        print(f"Petición registrada: {id_cancion} (en cola: {len(self._cola)})")

    def cmd_procesar(self):
        """PROCESAR — añade al final de la lista todas las canciones en cola."""
        n = len(self._cola)
        while not self._cola.es_vacia():
            cancion = self._cola.desencolar()
            nodo = self.lista.insertar_final(cancion)
            if self.actual is None:
                self.actual = nodo
        print(f"Procesadas {n} peticiones")

    def cmd_buscar_artista(self, artista):
        """BUSCAR_ARTISTA artista — lista las canciones del artista en la lista de reproducción."""
        canciones = self.lista.canciones_de(artista)
        ids = ", ".join(c.id for c in canciones)
        print(f"Canciones de {artista}: {ids}")

    def cmd_duracion(self):
        """DURACION — muestra la duración total de la lista (recursivo)."""
        total = self.lista.duracion_total_rec()
        n = len(self.lista)
        horas = total // 3600
        minutos = (total % 3600) // 60
        segundos = total % 60
        if horas > 0:
            fmt = f"{horas}:{minutos:02d}:{segundos:02d}"
        else:
            fmt = f"{minutos}:{segundos:02d}"
        print(f"Duración total: {fmt} ({n} canciones)")

    def cmd_ordenar(self, campo, metodo):
        """ORDENAR campo MERGE|INSERCION — ordena la lista manteniendo el actual."""
        from algoritmos import ordenar_insercion, mergesort
        claves = {
            "id": lambda c: c.id,
            "titulo": lambda c: c.titulo,
            "artista": lambda c: c.artista,
            "duracion": lambda c: c.duracion,
        }
        clave = claves.get(campo)
        if clave is None:
            print(f"Error: campo desconocido '{campo}'")
            return
        if metodo.upper() == "MERGE":
            mergesort(self.lista, clave)
        else:
            ordenar_insercion(self.lista, clave)
        print(f"Lista ordenada por {campo} ({metodo.upper()})")

    def cmd_ir_a(self, id_cancion):
        """IR_A id — mueve el actual a la canción con ese id."""
        nodo = self.lista.primero
        while nodo is not None:
            if nodo.dato.id == id_cancion:
                self.actual = nodo
                self._historial.push(self.actual.dato)
                print(f"Sonando: {self.actual.dato}")
                return
            nodo = nodo.sig
        print(f"Error: {id_cancion} no está en la lista de reproducción")

    def cmd_invertir(self):
        """INVERTIR — invierte el orden de la lista."""
        self.lista.invertir()
        print("Lista invertida")

    def cmd_historial(self, n):
        """HISTORIAL n — muestra las últimas n canciones reproducidas."""
        elementos = []
        for _ in range(n):
            if self._historial.es_vacia():
                break
            elementos.append(self._historial.pop().id)
        print(f"Historial (últimas {n}): {', '.join(elementos)}")
PYFILE

python3 -m unittest discover -s pruebas -q
git add reproductor.py
git commit -m "Crea reproductor.py con Reproductor y todos los comandos"
git push
echo "✓ Commit 32 hecho"
