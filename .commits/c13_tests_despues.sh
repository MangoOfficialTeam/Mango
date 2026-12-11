#!/bin/bash
# Commit 13 — 17:08 — Tests de insertar_despues en sus tres casos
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
        # Con un único nodo, primero y ultimo apuntan al mismo nodo.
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
        # Los vecinos se enlazan en los dos sentidos.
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
        # b pasa a ser el último; los enlaces apuntan correctamente.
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
        # La lista queda a - b - c; primero y ultimo no cambian.
        self.assertIs(lista.primero, a)
        self.assertIs(lista.ultimo, c)
        self.assertIs(a.sig, b)
        self.assertIs(b.ant, a)
        self.assertIs(b.sig, c)
        self.assertIs(c.ant, b)
        self.assertEqual(len(lista), 3)


if __name__ == "__main__":
    unittest.main()
PYFILE

python3 -m unittest discover -s pruebas -q
git add pruebas/test_estructuras.py
git commit -m "Añade tests de insertar_despues en sus tres casos"
git push
echo "✓ Commit 13 hecho — día 1 completo"
