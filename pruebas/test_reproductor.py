import io
import sys
import unittest

from cancion import Cancion
from reproductor import Reproductor


def _catalogo(*triples):
    """Crea una lista Python de Cancion a partir de (id, titulo, artista, dur)."""
    return [Cancion(i, t, a, d) for i, t, a, d in triples]


def _capturar(func, *args, **kwargs):
    """Ejecuta func(*args) capturando stdout y devuelve el texto."""
    buf = io.StringIO()
    sys.stdout = buf
    try:
        func(*args, **kwargs)
    finally:
        sys.stdout = sys.__stdout__
    return buf.getvalue().rstrip('\n')


CAT = _catalogo(
    ("C001", "Titulo A", "Artista X", 60),
    ("C002", "Titulo B", "Artista Y", 90),
    ("C003", "Titulo C", "Artista X", 120),
)


class PruebasReproductor(unittest.TestCase):

    def setUp(self):
        self.r = Reproductor(CAT)

    def test_agregar_primera_cancion_pasa_a_actual(self):
        self.r.cmd_agregar("C001")
        self.assertIsNotNone(self.r.actual)
        self.assertEqual(self.r.actual.dato.id, "C001")

    def test_agregar_id_inexistente(self):
        salida = _capturar(self.r.cmd_agregar, "C999")
        self.assertIn("no existe", salida)

    def test_mostrar_lista_vacia(self):
        salida = _capturar(self.r.cmd_mostrar)
        self.assertIn("0 canciones", salida)

    def test_mostrar_marca_actual(self):
        self.r.cmd_agregar("C001")
        self.r.cmd_agregar("C002")
        salida = _capturar(self.r.cmd_mostrar)
        lineas = salida.split('\n')
        # La primera canción debe estar marcada con *
        self.assertIn("* 1.", lineas[1])
        self.assertIn("  2.", lineas[2])

    def test_insertar_despues_actual(self):
        self.r.cmd_agregar("C001")
        self.r.cmd_agregar("C003")
        self.r.cmd_insertar("C002")
        # Lista debe ser C001, C002, C003
        nodo = self.r.lista.primero
        ids = []
        while nodo:
            ids.append(nodo.dato.id)
            nodo = nodo.sig
        self.assertEqual(ids, ["C001", "C002", "C003"])

    def test_eliminar_actual_mueve_a_siguiente(self):
        self.r.cmd_agregar("C001")
        self.r.cmd_agregar("C002")
        self.r.cmd_eliminar()
        # Tras eliminar C001 (actual), el nuevo actual es C002
        self.assertEqual(self.r.actual.dato.id, "C002")
        self.assertEqual(len(self.r.lista), 1)

    def test_deshacer_restaura_posicion(self):
        self.r.cmd_agregar("C001")
        self.r.cmd_agregar("C002")
        self.r.cmd_agregar("C003")
        # avanzar a C002 y eliminar
        self.r.actual = self.r.lista.primero.sig  # C002
        self.r.cmd_eliminar()
        self.r.cmd_deshacer()
        # C002 debe estar de vuelta en posición 2 (0-idx: 1)
        nodo = self.r.lista.primero
        ids = []
        while nodo:
            ids.append(nodo.dato.id)
            nodo = nodo.sig
        self.assertEqual(ids, ["C001", "C002", "C003"])

    def test_siguiente_avanza_actual(self):
        self.r.cmd_agregar("C001")
        self.r.cmd_agregar("C002")
        self.r.cmd_siguiente()
        self.assertEqual(self.r.actual.dato.id, "C002")

    def test_siguiente_en_ultimo_no_avanza(self):
        self.r.cmd_agregar("C001")
        self.r.cmd_siguiente()  # ya es el último
        self.assertEqual(self.r.actual.dato.id, "C001")

    def test_anterior_retrocede_actual(self):
        self.r.cmd_agregar("C001")
        self.r.cmd_agregar("C002")
        self.r.cmd_siguiente()   # C002
        self.r.cmd_anterior()    # vuelve a C001
        self.assertEqual(self.r.actual.dato.id, "C001")

    def test_buscar_artista(self):
        self.r.cmd_agregar("C001")
        self.r.cmd_agregar("C002")
        self.r.cmd_agregar("C003")
        salida = _capturar(self.r.cmd_buscar_artista, "Artista X")
        self.assertIn("C001", salida)
        self.assertIn("C003", salida)
        self.assertNotIn("C002", salida)

    def test_duracion_total(self):
        self.r.cmd_agregar("C001")  # 60s
        self.r.cmd_agregar("C002")  # 90s
        salida = _capturar(self.r.cmd_duracion)
        self.assertIn("2:30", salida)

    def test_pedir_id_inexistente(self):
        salida = _capturar(self.r.cmd_pedir, "C999")
        self.assertIn("no existe", salida)

    def test_procesar_anade_al_final(self):
        self.r.cmd_agregar("C001")
        self.r.cmd_pedir("C002")
        self.r.cmd_procesar()
        self.assertEqual(self.r.lista.ultimo.dato.id, "C002")
        self.assertEqual(len(self.r.lista), 2)


class PruebasActualTrasOrdenar(unittest.TestCase):  # regla 8: actual sigue siendo el mismo nodo

    def setUp(self):
        self.r = Reproductor(CAT)
        for id_cancion in ["C003", "C001", "C002"]:
            _capturar(self.r.cmd_agregar, id_cancion)
        _capturar(self.r.cmd_siguiente)  # actual pasa a C001, que esta en medio
        self.nodo = self.r.actual

    def comprobar_mismo_nodo(self):
        self.assertIs(self.r.actual, self.nodo)  # el mismo objeto, no una copia
        self.assertEqual(self.r.actual.dato.id, "C001")
        nodo = self.r.lista.primero
        while nodo is not None and nodo is not self.nodo:
            nodo = nodo.sig
        self.assertIs(nodo, self.nodo)  # y sigue enlazado dentro de la lista

    def test_ordenar_merge(self):
        for campo in ["titulo", "artista", "duracion"]:
            _capturar(self.r.cmd_ordenar, campo, "MERGE")
            self.comprobar_mismo_nodo()

    def test_ordenar_insercion(self):
        for campo in ["titulo", "artista", "duracion"]:
            _capturar(self.r.cmd_ordenar, campo, "INSERCION")
            self.comprobar_mismo_nodo()

    def test_invertir(self):
        _capturar(self.r.cmd_invertir)
        self.comprobar_mismo_nodo()

    def test_cambia_de_posicion_pero_no_de_nodo(self):
        _capturar(self.r.cmd_ordenar, "duracion", "MERGE")  # C001 es la mas corta
        self.assertIs(self.r.lista.primero, self.nodo)
        _capturar(self.r.cmd_invertir)  # al invertir pasa al final
        self.assertIs(self.r.lista.ultimo, self.nodo)
        self.comprobar_mismo_nodo()


if __name__ == "__main__":
    unittest.main()
