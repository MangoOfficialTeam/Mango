"""Pruebas de los datos utilizados por los experimentos."""
import unittest
from eficiencia.experimentos import (generar_canciones, generar_ids_busqueda,
    buscar_cancion, busqueda_secuencial, crear_lista)


class TestExperimentos(unittest.TestCase):
    def test_datos_reproducibles(self):
        a, b = generar_canciones(30), generar_canciones(30)
        self.assertEqual([(x.id, x.titulo, x.artista, x.duracion) for x in a],
                         [(x.id, x.titulo, x.artista, x.duracion) for x in b])
        self.assertEqual(generar_ids_busqueda(30), generar_ids_busqueda(30))

    def test_busquedas_coinciden_con_aciertos_y_fallos(self):
        catalogo = generar_canciones(30)
        for posicion, codigo in enumerate(generar_ids_busqueda(30, 100)):
            secuencial = busqueda_secuencial(catalogo, codigo)
            self.assertIs(secuencial, buscar_cancion(catalogo, codigo))
            self.assertEqual(secuencial is not None, posicion % 2 == 0)

    def test_duraciones_coinciden_en_lista_pequena(self):
        lista = crear_lista(generar_canciones(30), 'ordenado')
        self.assertEqual(lista.duracion_total(), lista.duracion_total_rec())

    def test_recursion_supera_limite_y_iterativa_funciona(self):
        import sys
        lista = crear_lista(generar_canciones(sys.getrecursionlimit() + 10), 'ordenado')
        self.assertGreater(lista.duracion_total(), 0)
        with self.assertRaises(RecursionError):
            lista.duracion_total_rec()


if __name__ == '__main__':
    unittest.main()
