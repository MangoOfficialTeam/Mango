#!/bin/bash
# Commit 10 — 14:47 — Tests de insertar_final y es_vacia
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


if __name__ == "__main__":
    unittest.main()
PYFILE

python3 -m unittest discover -s pruebas -q
git add pruebas/test_estructuras.py
git commit -m "Añade tests de insertar_final y de es_vacia"
git push
echo "✓ Commit 10 hecho"
