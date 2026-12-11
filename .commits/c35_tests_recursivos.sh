#!/bin/bash
# Commit 35 — 15:40 — Tests de los métodos recursivos D1-D3 de ListaDoble
set -e
cd /home/marcos/proyectos/Mango-PEL

cat > pruebas/test_recursivos.py << 'PYFILE'
import unittest

from cancion import Cancion
from estructuras import ListaDoble


def _lista_canciones(*datos):
    """Crea una ListaDoble de Cancion a partir de (id, titulo, artista, dur)."""
    lista = ListaDoble()
    for id_, titulo, artista, dur in datos:
        lista.insertar_final(Cancion(id_, titulo, artista, dur))
    return lista


class PruebasDuracionRec(unittest.TestCase):

    def test_lista_vacia(self):
        lista = ListaDoble()
        # duracion_total_rec en lista vacía necesita que los nodos no tengan .dato.duracion
        # En lista vacía nodo=None → devuelve 0
        # Pero como la lista tiene Nodo con dato=Cancion, en lista vacía no hay nodos.
        # La función llama con nodo=primero=None → devuelve 0.
        # Necesitamos adaptar: duracion_total_rec debería funcionar con lista vacía.
        # La lista vacía tiene primero=None → caso base → 0 ✓
        self.assertEqual(lista.duracion_total(), 0)

    def test_una_cancion(self):
        lista = _lista_canciones(("C1", "T", "A", 90))
        self.assertEqual(lista.duracion_total_rec(), 90)
        self.assertEqual(lista.duracion_total(), 90)

    def test_varias_canciones(self):
        lista = _lista_canciones(
            ("C1", "T1", "A", 60),
            ("C2", "T2", "A", 90),
            ("C3", "T3", "A", 30),
        )
        self.assertEqual(lista.duracion_total_rec(), 180)
        self.assertEqual(lista.duracion_total(), 180)

    def test_rec_e_iterativo_coinciden(self):
        lista = _lista_canciones(
            ("C1", "T1", "A", 100),
            ("C2", "T2", "B", 200),
            ("C3", "T3", "C", 300),
        )
        self.assertEqual(lista.duracion_total_rec(), lista.duracion_total())


class PruebasCancionesDe(unittest.TestCase):

    def test_artista_no_presente(self):
        lista = _lista_canciones(("C1", "T", "A", 60))
        self.assertEqual(lista.canciones_de("Z"), [])

    def test_artista_presente(self):
        lista = _lista_canciones(
            ("C1", "T1", "A", 60),
            ("C2", "T2", "B", 60),
            ("C3", "T3", "A", 60),
        )
        result = lista.canciones_de("A")
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0].id, "C1")
        self.assertEqual(result[1].id, "C3")

    def test_lista_vacia(self):
        lista = ListaDoble()
        self.assertEqual(lista.canciones_de("X"), [])


class PruebasInvertir(unittest.TestCase):

    def _ids(self, lista):
        ids = []
        nodo = lista.primero
        while nodo:
            ids.append(nodo.dato.id)
            nodo = nodo.sig
        return ids

    def test_invertir_lista_vacia(self):
        lista = ListaDoble()
        lista.invertir()
        self.assertTrue(lista.es_vacia())

    def test_invertir_un_elemento(self):
        lista = _lista_canciones(("C1", "T", "A", 60))
        lista.invertir()
        self.assertEqual(self._ids(lista), ["C1"])

    def test_invertir_dos_elementos(self):
        lista = _lista_canciones(("C1", "T1", "A", 60), ("C2", "T2", "A", 60))
        lista.invertir()
        self.assertEqual(self._ids(lista), ["C2", "C1"])

    def test_invertir_tres_elementos(self):
        lista = _lista_canciones(
            ("C1", "T1", "A", 60),
            ("C2", "T2", "A", 60),
            ("C3", "T3", "A", 60),
        )
        lista.invertir()
        self.assertEqual(self._ids(lista), ["C3", "C2", "C1"])

    def test_punteros_ant_correctos_tras_invertir(self):
        lista = _lista_canciones(("C1", "T1", "A", 60), ("C2", "T2", "A", 60), ("C3", "T3", "A", 60))
        lista.invertir()
        self.assertIsNone(lista.primero.ant)
        actual = lista.primero.sig
        while actual is not None:
            self.assertIs(actual.ant.sig, actual)
            actual = actual.sig
        self.assertIsNone(lista.ultimo.sig)

    def test_invertir_doble_es_identidad(self):
        lista = _lista_canciones(("C1", "T1", "A", 60), ("C2", "T2", "A", 60), ("C3", "T3", "A", 60))
        lista.invertir()
        lista.invertir()
        self.assertEqual(self._ids(lista), ["C1", "C2", "C3"])


if __name__ == "__main__":
    unittest.main()
PYFILE

python3 -m unittest discover -s pruebas -q
git add pruebas/test_recursivos.py
git commit -m "Añade tests de los métodos recursivos D1 (duración), D2 (canciones_de) y D3 (invertir)"
git push
echo "✓ Commit 35 hecho"
