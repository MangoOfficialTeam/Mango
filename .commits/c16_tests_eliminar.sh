#!/bin/bash
# Commit 16 — 10:48 — Tests de eliminar (4 casos) + verificar ant/sig=None
set -e
cd /home/marcos/proyectos/Mango-PEL

cat > pruebas/test_estructuras.py << 'PYFILE'
import unittest

from estructuras import ListaDoble


class PruebasListaDoble(unittest.TestCase):

    # --- es_vacia y __len__ ---

    def test_lista_nueva_es_vacia(self):
        lista = ListaDoble()
        self.assertTrue(lista.es_vacia())
        self.assertEqual(len(lista), 0)
        self.assertIsNone(lista.primero)
        self.assertIsNone(lista.ultimo)

    # --- insertar_final ---

    def test_insertar_final_en_lista_vacia(self):
        lista = ListaDoble()
        nodo = lista.insertar_final("a")
        self.assertIs(lista.primero, nodo)
        self.assertIs(lista.ultimo, nodo)
        self.assertIsNone(nodo.ant)
        self.assertIsNone(nodo.sig)
        self.assertEqual(len(lista), 1)
        self.assertFalse(lista.es_vacia())

    def test_insertar_final_varias_veces(self):
        lista = ListaDoble()
        a = lista.insertar_final("a")
        b = lista.insertar_final("b")
        self.assertIs(lista.primero, a)
        self.assertIs(lista.ultimo, b)
        self.assertIs(a.sig, b)
        self.assertIs(b.ant, a)
        self.assertIsNone(a.ant)
        self.assertIsNone(b.sig)
        self.assertEqual(len(lista), 2)

    # --- insertar_despues ---

    def test_insertar_despues_en_lista_vacia(self):
        lista = ListaDoble()
        nodo = lista.insertar_despues(None, "a")
        self.assertIs(lista.primero, nodo)
        self.assertIs(lista.ultimo, nodo)
        self.assertIsNone(nodo.ant)
        self.assertIsNone(nodo.sig)
        self.assertEqual(len(lista), 1)

    def test_insertar_despues_tras_ultimo(self):
        lista = ListaDoble()
        a = lista.insertar_final("a")
        b = lista.insertar_despues(a, "b")
        self.assertIs(lista.primero, a)
        self.assertIs(lista.ultimo, b)
        self.assertIs(a.sig, b)
        self.assertIs(b.ant, a)
        self.assertIsNone(b.sig)
        self.assertEqual(len(lista), 2)

    def test_insertar_despues_en_medio(self):
        lista = ListaDoble()
        a = lista.insertar_final("a")
        c = lista.insertar_final("c")
        b = lista.insertar_despues(a, "b")
        self.assertIs(lista.primero, a)
        self.assertIs(lista.ultimo, c)
        self.assertIs(a.sig, b)
        self.assertIs(b.ant, a)
        self.assertIs(b.sig, c)
        self.assertIs(c.ant, b)
        self.assertEqual(len(lista), 3)

    # --- eliminar ---

    def test_eliminar_unico_nodo(self):
        lista = ListaDoble()
        nodo = lista.insertar_final("x")
        lista.eliminar(nodo)
        self.assertTrue(lista.es_vacia())
        self.assertIsNone(lista.primero)
        self.assertIsNone(lista.ultimo)
        # El nodo eliminado no debe apuntar a nada.
        self.assertIsNone(nodo.ant)
        self.assertIsNone(nodo.sig)

    def test_eliminar_primer_nodo(self):
        lista = ListaDoble()
        a = lista.insertar_final("a")
        b = lista.insertar_final("b")
        lista.eliminar(a)
        self.assertIs(lista.primero, b)
        self.assertIsNone(lista.primero.ant)
        self.assertEqual(len(lista), 1)
        self.assertIsNone(a.ant)
        self.assertIsNone(a.sig)

    def test_eliminar_ultimo_nodo(self):
        lista = ListaDoble()
        a = lista.insertar_final("a")
        b = lista.insertar_final("b")
        lista.eliminar(b)
        self.assertIs(lista.ultimo, a)
        self.assertIsNone(lista.ultimo.sig)
        self.assertEqual(len(lista), 1)
        self.assertIsNone(b.ant)
        self.assertIsNone(b.sig)

    def test_eliminar_nodo_interior(self):
        lista = ListaDoble()
        a = lista.insertar_final("a")
        b = lista.insertar_final("b")
        c = lista.insertar_final("c")
        lista.eliminar(b)
        self.assertIs(a.sig, c)
        self.assertIs(c.ant, a)
        self.assertEqual(len(lista), 2)
        self.assertIsNone(b.ant)
        self.assertIsNone(b.sig)


if __name__ == "__main__":
    unittest.main()
PYFILE

python3 -m unittest discover -s pruebas -q
git add pruebas/test_estructuras.py
git commit -m "Añade tests de eliminar en sus cuatro casos y comprueba ant/sig=None"
git push
echo "✓ Commit 16 hecho"
