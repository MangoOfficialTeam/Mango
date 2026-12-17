import random
import unittest

from estructuras import ListaDoble
from algoritmos import ordenar_insercion, busqueda_binaria, busqueda_secuencial, mergesort
from cancion import Cancion
from catalogo import buscar_cancion, buscar_cancion_rec, cargar_catalogo, _insertion_sort

RAIZ = __file__.replace("\\", "/").rsplit("/", 2)[0]  # carpeta del proyecto, padre de pruebas/


def _datos(lista):
    """Extrae los datos de una ListaDoble en una lista de Python."""
    resultado = []
    actual = lista.primero
    while actual is not None:
        resultado.append(actual.dato)
        actual = actual.sig
    return resultado


class PruebasOrdenarInsercion(unittest.TestCase):

    def test_lista_vacia(self):
        lista = ListaDoble()
        ordenar_insercion(lista)
        self.assertTrue(lista.es_vacia())

    def test_lista_un_elemento(self):
        lista = ListaDoble()
        lista.insertar_final(5)
        ordenar_insercion(lista)
        self.assertEqual(_datos(lista), [5])

    def test_lista_ya_ordenada(self):
        lista = ListaDoble()
        for v in [1, 2, 3, 4]:
            lista.insertar_final(v)
        ordenar_insercion(lista)
        self.assertEqual(_datos(lista), [1, 2, 3, 4])

    def test_lista_inversa(self):
        lista = ListaDoble()
        for v in [4, 3, 2, 1]:
            lista.insertar_final(v)
        ordenar_insercion(lista)
        self.assertEqual(_datos(lista), [1, 2, 3, 4])

    def test_lista_desordenada(self):
        lista = ListaDoble()
        for v in [3, 1, 4, 1, 5, 9, 2, 6]:
            lista.insertar_final(v)
        ordenar_insercion(lista)
        self.assertEqual(_datos(lista), sorted([3, 1, 4, 1, 5, 9, 2, 6]))

    def test_estable_orden_relativo(self):
        # Dos pares con la misma clave deben mantener su orden original.
        lista = ListaDoble()
        lista.insertar_final(("b", 1))
        lista.insertar_final(("a", 2))
        lista.insertar_final(("b", 3))
        ordenar_insercion(lista, clave=lambda x: x[0])
        datos = _datos(lista)
        self.assertEqual(datos[0], ("a", 2))
        # Los dos elementos con clave "b" deben mantener su orden: 1 antes que 3.
        self.assertEqual(datos[1][1], 1)
        self.assertEqual(datos[2][1], 3)

    def test_punteros_ant_correctos_tras_ordenar(self):
        lista = ListaDoble()
        for v in [3, 1, 2]:
            lista.insertar_final(v)
        ordenar_insercion(lista)
        # Verificar que los punteros ant están bien enlazados.
        self.assertIsNone(lista.primero.ant)
        actual = lista.primero.sig
        while actual is not None:
            self.assertIs(actual.ant.sig, actual)
            actual = actual.sig
        self.assertIsNone(lista.ultimo.sig)


class PruebasBusquedaBinaria(unittest.TestCase):

    def _lista_ordenada(self, valores):
        lista = ListaDoble()
        for v in valores:
            lista.insertar_final(v)
        return lista

    def test_buscar_en_lista_vacia(self):
        lista = ListaDoble()
        self.assertIsNone(busqueda_binaria(lista, 5))

    def test_buscar_elemento_existente(self):
        lista = self._lista_ordenada([10, 20, 30, 40, 50])
        nodo = busqueda_binaria(lista, 30)
        self.assertIsNotNone(nodo)
        self.assertEqual(nodo.dato, 30)

    def test_buscar_primero(self):
        lista = self._lista_ordenada([1, 2, 3])
        nodo = busqueda_binaria(lista, 1)
        self.assertIs(nodo, lista.primero)

    def test_buscar_ultimo(self):
        lista = self._lista_ordenada([1, 2, 3])
        nodo = busqueda_binaria(lista, 3)
        self.assertIs(nodo, lista.ultimo)

    def test_buscar_inexistente(self):
        lista = self._lista_ordenada([1, 2, 4, 8])
        self.assertIsNone(busqueda_binaria(lista, 5))


def _catalogo(ids):
    return [Cancion(i, "Título " + i, "Artista", 180) for i in ids]   # solo importa el id


class PruebasBusquedaSecuencial(unittest.TestCase):      # E3

    def test_catalogo_vacio(self):
        self.assertIsNone(busqueda_secuencial([], "C001"))

    def test_un_elemento(self):
        self.assertEqual(busqueda_secuencial(_catalogo(["C001"]), "C001").id, "C001")
        self.assertIsNone(busqueda_secuencial(_catalogo(["C001"]), "C002"))

    def test_primero_y_ultimo(self):
        catalogo = _catalogo(["C001", "C003", "C005"])
        self.assertIs(busqueda_secuencial(catalogo, "C001"), catalogo[0])
        self.assertIs(busqueda_secuencial(catalogo, "C005"), catalogo[2])

    def test_inexistente(self):
        catalogo = _catalogo(["C001", "C003", "C005"])
        self.assertIsNone(busqueda_secuencial(catalogo, "C000"))      # menor que todos
        self.assertIsNone(busqueda_secuencial(catalogo, "C004"))      # hueco en medio
        self.assertIsNone(busqueda_secuencial(catalogo, "C999"))      # mayor que todos

    def test_catalogo_desordenado(self):
        catalogo = _catalogo(["C007", "C002", "C005"])                # no necesita orden
        self.assertIs(busqueda_secuencial(catalogo, "C005"), catalogo[2])


class PruebasBuscarCancion(unittest.TestCase):  # E2: binaria iterativa del catalogo

    def buscar(self, catalogo, id_cancion):
        return buscar_cancion(catalogo, id_cancion)

    def test_catalogo_vacio(self):
        self.assertIsNone(self.buscar([], "C001"))

    def test_un_elemento(self):
        catalogo = _catalogo(["C001"])
        self.assertIs(self.buscar(catalogo, "C001"), catalogo[0])
        self.assertIsNone(self.buscar(catalogo, "C002"))

    def test_primero_medio_ultimo(self):
        catalogo = _catalogo(["C001", "C003", "C005", "C007", "C009"])
        self.assertIs(self.buscar(catalogo, "C001"), catalogo[0])
        self.assertIs(self.buscar(catalogo, "C005"), catalogo[2])
        self.assertIs(self.buscar(catalogo, "C009"), catalogo[4])

    def test_inexistentes(self):
        catalogo = _catalogo(["C001", "C003", "C005", "C007", "C009"])
        self.assertIsNone(self.buscar(catalogo, "C000"))  # menor que todos
        self.assertIsNone(self.buscar(catalogo, "C004"))  # hueco en medio
        self.assertIsNone(self.buscar(catalogo, "C999"))  # mayor que todos

    def test_tamano_par(self):
        catalogo = _catalogo(["C002", "C004", "C006", "C008"])  # con tamano par el medio cae a la izquierda
        for i in range(len(catalogo)):
            self.assertIs(self.buscar(catalogo, catalogo[i].id), catalogo[i])


class PruebasBuscarCancionRec(PruebasBuscarCancion):  # D4: hereda los mismos casos

    def buscar(self, catalogo, id_cancion):
        return buscar_cancion_rec(catalogo, id_cancion)

    def test_subintervalo(self):
        catalogo = _catalogo(["C001", "C003", "C005", "C007", "C009"])
        self.assertIsNone(buscar_cancion_rec(catalogo, "C001", 2, 4))  # C001 queda fuera de [2, 4]
        self.assertIs(buscar_cancion_rec(catalogo, "C009", 2, 4), catalogo[4])


class PruebasBusquedasCoinciden(unittest.TestCase):  # las tres busquedas dan lo mismo

    def comprobar(self, catalogo, ids_buscados):
        for id_cancion in ids_buscados:
            esperado = busqueda_secuencial(catalogo, id_cancion)  # la secuencial sirve de referencia
            self.assertIs(buscar_cancion(catalogo, id_cancion), esperado)
            self.assertIs(buscar_cancion_rec(catalogo, id_cancion), esperado)

    def test_catalogo_aleatorio(self):
        generador = random.Random(2026)  # semilla fija, siempre el mismo catalogo
        lista_ids = ["C%04d" % k for k in range(1000) if generador.random() < 0.3]  # sale ya ordenado
        buscados = ["C%04d" % k for k in range(1000)]  # existentes e inexistentes
        self.comprobar(_catalogo(lista_ids), buscados)

    def test_catalogo_anexo_b(self):
        catalogo = _catalogo(["C001", "C002", "C003", "C004", "C005", "C006", "C007", "C008"])
        self.comprobar(catalogo, ["C000", "C001", "C004", "C008", "C009", "C099"])


def _ids(catalogo):
    return [c.id for c in catalogo]


def _por_id(c):
    return c.id


class PruebasInsercionCatalogo(unittest.TestCase):  # F1: insercion sobre el list del catalogo

    def test_vacio(self):
        catalogo = []
        _insertion_sort(catalogo, key=_por_id)
        self.assertEqual(catalogo, [])

    def test_un_elemento(self):
        catalogo = _catalogo(["C001"])
        _insertion_sort(catalogo, key=_por_id)
        self.assertEqual(_ids(catalogo), ["C001"])

    def test_desordenado_anexo_b(self):
        catalogo = _catalogo(["C007", "C002", "C005", "C001", "C008", "C004", "C006", "C003"])  # orden del csv
        _insertion_sort(catalogo, key=_por_id)
        self.assertEqual(_ids(catalogo), ["C001", "C002", "C003", "C004", "C005", "C006", "C007", "C008"])

    def test_ya_ordenado(self):
        catalogo = _catalogo(["C001", "C002", "C003"])
        _insertion_sort(catalogo, key=_por_id)
        self.assertEqual(_ids(catalogo), ["C001", "C002", "C003"])

    def test_orden_inverso(self):
        catalogo = _catalogo(["C004", "C003", "C002", "C001"])
        _insertion_sort(catalogo, key=_por_id)
        self.assertEqual(_ids(catalogo), ["C001", "C002", "C003", "C004"])

    def test_estable_con_claves_repetidas(self):
        catalogo = [Cancion("C010", "A", "X", 200), Cancion("C020", "B", "X", 150),
                    Cancion("C030", "C", "X", 200), Cancion("C040", "D", "X", 150)]
        _insertion_sort(catalogo, key=lambda c: c.duracion)
        self.assertEqual(_ids(catalogo), ["C020", "C040", "C010", "C030"])  # los iguales no cambian de orden

    def test_estable_todas_iguales(self):
        catalogo = _catalogo(["C003", "C001", "C002"])  # todas duran 180
        _insertion_sort(catalogo, key=lambda c: c.duracion)
        self.assertEqual(_ids(catalogo), ["C003", "C001", "C002"])

    def test_cargar_catalogo_anexo_b(self):
        catalogo = cargar_catalogo(RAIZ + "/datos/catalogo_anexoB.csv")
        self.assertEqual(_ids(catalogo), ["C001", "C002", "C003", "C004", "C005", "C006", "C007", "C008"])
        self.assertEqual(catalogo[6].titulo, "Río de invierno")  # se lee bien en utf-8
        self.assertEqual(catalogo[5].duracion, 305)  # la duracion se guarda como entero


def _lista_anexo_b():
    lista = ListaDoble()
    for c in cargar_catalogo(RAIZ + "/datos/catalogo_anexoB.csv"):
        lista.insertar_final(c)
    return lista


def _ids_lista(lista):
    return [c.id for c in _datos(lista)]


def _por_duracion(c):
    return c.duracion


def _por_artista(c):
    return c.artista


# Ordenar por duracion y despues por artista: si el segundo orden es estable,
# dentro de cada artista las canciones siguen de la mas corta a la mas larga.
POR_DURACION = ["C008", "C005", "C002", "C003", "C004", "C007", "C001", "C006"]
POR_ARTISTA_Y_DURACION = [
    "C008", "C003",  # Kilómetro Sur: 3:00, 3:47
    "C002", "C001",  # Los Faros: 3:32, 4:23
    "C004", "C007",  # Marta Solé: 3:51, 4:05
    "C005", "C006",  # Nube Alta: 3:18, 5:05
]


class PruebasEstabilidadEncadenada(unittest.TestCase):  # F: las dos ordenaciones de la lista son estables

    def ordenar_dos_veces(self, primera, segunda):
        lista = _lista_anexo_b()
        primera(lista, _por_duracion)
        self.assertEqual(_ids_lista(lista), POR_DURACION)
        segunda(lista, _por_artista)
        self.assertEqual(_ids_lista(lista), POR_ARTISTA_Y_DURACION)

    def test_merge_y_merge(self):
        self.ordenar_dos_veces(mergesort, mergesort)

    def test_insercion_e_insercion(self):
        self.ordenar_dos_veces(ordenar_insercion, ordenar_insercion)

    def test_merge_e_insercion(self):
        self.ordenar_dos_veces(mergesort, ordenar_insercion)

    def test_insercion_y_merge(self):
        self.ordenar_dos_veces(ordenar_insercion, mergesort)


if __name__ == "__main__":
    unittest.main()
