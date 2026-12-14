import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from estructuras import Pila, Cola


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


class TestCola(unittest.TestCase):

    def test_cola_nueva_esta_vacia(self):
        c = Cola()
        self.assertTrue(c.es_vacia())
        self.assertEqual(len(c), 0)

    def test_encolar_un_elemento_deja_de_estar_vacia(self):
        c = Cola()
        c.encolar(1)
        self.assertFalse(c.es_vacia())
        self.assertEqual(len(c), 1)

    def test_orden_fifo(self):
        c = Cola()
        c.encolar("a")
        c.encolar("b")
        c.encolar("c")
        self.assertEqual(c.desencolar(), "a")
        self.assertEqual(c.desencolar(), "b")
        self.assertEqual(c.desencolar(), "c")

    def test_frente_no_elimina_el_elemento(self):
        c = Cola()
        c.encolar(99)
        self.assertEqual(c.frente(), 99)
        self.assertEqual(c.frente(), 99)
        self.assertEqual(len(c), 1)

    def test_len_aumenta_y_disminuye(self):
        c = Cola()
        for i in range(4):
            c.encolar(i)
        self.assertEqual(len(c), 4)
        c.desencolar()
        self.assertEqual(len(c), 3)

    def test_desencolar_vacia_lanza_indexerror(self):
        c = Cola()
        with self.assertRaises(IndexError):
            c.desencolar()

    def test_frente_vacia_lanza_indexerror(self):
        c = Cola()
        with self.assertRaises(IndexError):
            c.frente()

    def test_encolar_en_cola_vacia_frente_y_final_son_el_mismo_nodo(self):
        c = Cola()
        c.encolar("x")
        # Frente y final deben ser el mismo nodo internamente.
        self.assertIs(c._frente, c._final)

    def test_desencolar_el_ultimo_deja_frente_y_final_a_none(self):
        c = Cola()
        c.encolar("x")
        c.desencolar()
        self.assertIsNone(c._frente)
        self.assertIsNone(c._final)
        self.assertTrue(c.es_vacia())

    def test_desencolar_hasta_vacia_y_volver_a_encolar(self):
        c = Cola()
        c.encolar(1)
        c.encolar(2)
        c.desencolar()
        c.desencolar()
        self.assertTrue(c.es_vacia())
        c.encolar(3)
        self.assertEqual(c.frente(), 3)
        self.assertIs(c._frente, c._final)


if __name__ == "__main__":
    unittest.main()
