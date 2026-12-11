#!/bin/bash
# Commit 25 — 17:20 — Tests de insertion sort y búsqueda binaria
set -e
cd /home/marcos/proyectos/Mango-PEL

cat > pruebas/test_algoritmos.py << 'PYFILE'
import unittest

from estructuras import ListaDoble
from algoritmos import ordenar_insercion, busqueda_binaria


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


if __name__ == "__main__":
    unittest.main()
PYFILE

python3 -m unittest discover -s pruebas -q
git add pruebas/test_algoritmos.py
git commit -m "Añade tests de insertion sort y búsqueda binaria"
git push
echo "✓ Commit 25 hecho — día 2 completo"
