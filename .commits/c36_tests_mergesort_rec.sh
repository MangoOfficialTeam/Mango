#!/bin/bash
# Commit 36 — 16:15 — Tests de mergesort y búsqueda binaria recursiva (D4, D5)
set -e
cd /home/marcos/proyectos/Mango-PEL

cat > pruebas/test_algoritmos_rec.py << 'PYFILE'
import unittest

from estructuras import ListaDoble
from algoritmos import mergesort, busqueda_binaria_rec


def _lista(*valores):
    lista = ListaDoble()
    for v in valores:
        lista.insertar_final(v)
    return lista


def _datos(lista):
    resultado = []
    nodo = lista.primero
    while nodo:
        resultado.append(nodo.dato)
        nodo = nodo.sig
    return resultado


class PruebasMergesort(unittest.TestCase):

    def test_lista_vacia(self):
        lista = ListaDoble()
        mergesort(lista)
        self.assertTrue(lista.es_vacia())

    def test_un_elemento(self):
        lista = _lista(5)
        mergesort(lista)
        self.assertEqual(_datos(lista), [5])

    def test_dos_elementos_desordenados(self):
        lista = _lista(3, 1)
        mergesort(lista)
        self.assertEqual(_datos(lista), [1, 3])

    def test_lista_ya_ordenada(self):
        lista = _lista(1, 2, 3, 4, 5)
        mergesort(lista)
        self.assertEqual(_datos(lista), [1, 2, 3, 4, 5])

    def test_lista_inversa(self):
        lista = _lista(5, 4, 3, 2, 1)
        mergesort(lista)
        self.assertEqual(_datos(lista), [1, 2, 3, 4, 5])

    def test_lista_desordenada(self):
        vals = [3, 1, 4, 1, 5, 9, 2, 6]
        lista = _lista(*vals)
        mergesort(lista)
        self.assertEqual(_datos(lista), sorted(vals))

    def test_estable(self):
        lista = _lista(("b", 1), ("a", 2), ("b", 3))
        mergesort(lista, clave=lambda x: x[0])
        datos = _datos(lista)
        self.assertEqual(datos[0], ("a", 2))
        self.assertEqual(datos[1][1], 1)  # primer "b" mantiene su posición
        self.assertEqual(datos[2][1], 3)

    def test_punteros_correctos(self):
        lista = _lista(3, 1, 4, 1, 5)
        mergesort(lista)
        self.assertIsNone(lista.primero.ant)
        actual = lista.primero.sig
        while actual:
            self.assertIs(actual.ant.sig, actual)
            actual = actual.sig
        self.assertIsNone(lista.ultimo.sig)


class PruebasBusquedaRec(unittest.TestCase):

    def _lista_ord(self, *vals):
        lista = ListaDoble()
        for v in sorted(vals):
            lista.insertar_final(v)
        return lista

    def test_vacia(self):
        lista = ListaDoble()
        self.assertIsNone(busqueda_binaria_rec(lista, 5))

    def test_encontrado_en_medio(self):
        lista = self._lista_ord(10, 20, 30, 40, 50)
        nodo = busqueda_binaria_rec(lista, 30)
        self.assertIsNotNone(nodo)
        self.assertEqual(nodo.dato, 30)

    def test_encontrado_primero(self):
        lista = self._lista_ord(1, 2, 3)
        nodo = busqueda_binaria_rec(lista, 1)
        self.assertIs(nodo, lista.primero)

    def test_encontrado_ultimo(self):
        lista = self._lista_ord(1, 2, 3)
        nodo = busqueda_binaria_rec(lista, 3)
        self.assertIs(nodo, lista.ultimo)

    def test_no_encontrado(self):
        lista = self._lista_ord(1, 2, 4, 8)
        self.assertIsNone(busqueda_binaria_rec(lista, 5))


if __name__ == "__main__":
    unittest.main()
PYFILE

python3 -m unittest discover -s pruebas -q
git add pruebas/test_algoritmos_rec.py
git commit -m "Añade tests de mergesort (D5) y búsqueda binaria recursiva (D4)"
git push
echo "✓ Commit 36 hecho"
