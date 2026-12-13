import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from estructuras import Pila


class TestPila(unittest.TestCase):

    def test_pila_nueva_esta_vacia(self):
        p = Pila()
        self.assertTrue(p.es_vacia())
        self.assertEqual(len(p), 0)

    def test_apilar_un_elemento_deja_de_estar_vacia(self):
        p = Pila()
        p.apilar(1)
        self.assertFalse(p.es_vacia())
        self.assertEqual(len(p), 1)

    def test_orden_lifo(self):
        p = Pila()
        p.apilar("a")
        p.apilar("b")
        p.apilar("c")
        self.assertEqual(p.desapilar(), "c")
        self.assertEqual(p.desapilar(), "b")
        self.assertEqual(p.desapilar(), "a")

    def test_cima_no_elimina_el_elemento(self):
        p = Pila()
        p.apilar(42)
        self.assertEqual(p.cima(), 42)
        self.assertEqual(p.cima(), 42)
        self.assertEqual(len(p), 1)

    def test_len_aumenta_y_disminuye(self):
        p = Pila()
        for i in range(5):
            p.apilar(i)
        self.assertEqual(len(p), 5)
        p.desapilar()
        self.assertEqual(len(p), 4)

    def test_desapilar_vacia_lanza_indexerror(self):
        p = Pila()
        with self.assertRaises(IndexError):
            p.desapilar()

    def test_cima_vacia_lanza_indexerror(self):
        p = Pila()
        with self.assertRaises(IndexError):
            p.cima()

    def test_desapilar_hasta_vacia_y_volver_a_apilar(self):
        p = Pila()
        p.apilar(1)
        p.desapilar()
        self.assertTrue(p.es_vacia())
        p.apilar(2)
        self.assertEqual(p.cima(), 2)


if __name__ == "__main__":
    unittest.main()
