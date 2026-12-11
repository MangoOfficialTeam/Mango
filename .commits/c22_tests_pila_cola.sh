#!/bin/bash
# Commit 22 — 15:08 — Tests de Pila y Cola
set -e
cd /home/marcos/proyectos/Mango-PEL

cat > pruebas/test_pila_cola.py << 'PYFILE'
import unittest

from estructuras import Pila, Cola


class PruebasPila(unittest.TestCase):

    def test_pila_nueva_vacia(self):
        p = Pila()
        self.assertTrue(p.es_vacia())
        self.assertEqual(len(p), 0)

    def test_push_incrementa_tamanio(self):
        p = Pila()
        p.push(1)
        p.push(2)
        self.assertEqual(len(p), 2)
        self.assertFalse(p.es_vacia())

    def test_cima_sin_desapilar(self):
        p = Pila()
        p.push("a")
        p.push("b")
        self.assertEqual(p.cima(), "b")
        self.assertEqual(len(p), 2)  # no cambió el tamaño

    def test_pop_orden_lifo(self):
        p = Pila()
        p.push(1)
        p.push(2)
        p.push(3)
        self.assertEqual(p.pop(), 3)
        self.assertEqual(p.pop(), 2)
        self.assertEqual(p.pop(), 1)
        self.assertTrue(p.es_vacia())

    def test_pop_en_pila_vacia_lanza_error(self):
        p = Pila()
        with self.assertRaises(IndexError):
            p.pop()

    def test_cima_en_pila_vacia_lanza_error(self):
        p = Pila()
        with self.assertRaises(IndexError):
            p.cima()


class PruebasCola(unittest.TestCase):

    def test_cola_nueva_vacia(self):
        c = Cola()
        self.assertTrue(c.es_vacia())
        self.assertEqual(len(c), 0)

    def test_encolar_incrementa_tamanio(self):
        c = Cola()
        c.encolar("x")
        c.encolar("y")
        self.assertEqual(len(c), 2)

    def test_ver_frente_sin_desencolar(self):
        c = Cola()
        c.encolar("primero")
        c.encolar("segundo")
        self.assertEqual(c.ver_frente(), "primero")
        self.assertEqual(len(c), 2)

    def test_desencolar_orden_fifo(self):
        c = Cola()
        c.encolar("a")
        c.encolar("b")
        c.encolar("c")
        self.assertEqual(c.desencolar(), "a")
        self.assertEqual(c.desencolar(), "b")
        self.assertEqual(c.desencolar(), "c")
        self.assertTrue(c.es_vacia())

    def test_desencolar_en_cola_vacia_lanza_error(self):
        c = Cola()
        with self.assertRaises(IndexError):
            c.desencolar()

    def test_frente_y_final_correctos_tras_desencolar(self):
        c = Cola()
        c.encolar(1)
        c.encolar(2)
        c.desencolar()
        # Después de sacar el frente, frente apunta al segundo nodo.
        self.assertEqual(c.ver_frente(), 2)
        self.assertIs(c.frente, c.final)  # solo queda un nodo


if __name__ == "__main__":
    unittest.main()
PYFILE

python3 -m unittest discover -s pruebas -q
git add pruebas/test_pila_cola.py
git commit -m "Añade tests de Pila y Cola"
git push
echo "✓ Commit 22 hecho"
