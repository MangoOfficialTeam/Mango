#!/bin/bash
# Commit 37 — 16:50 — Test de integración: Anexo B pasa sin diferencias
set -e
cd /home/marcos/proyectos/Mango-PEL

# Verificar que la salida coincide exactamente con la esperada
python3 main.py datos/catalogo_anexoB.csv datos/comandos_anexoB.txt > /tmp/salida_actual.txt

if diff /tmp/salida_actual.txt datos/esperada_anexoB.txt; then
    echo "✓ Anexo B: sin diferencias"
else
    echo "✗ Diferencias encontradas en Anexo B"
    exit 1
fi

python3 -m unittest discover -s pruebas -q

git add -A
git commit -m "Test de integración Anexo B pasa sin diferencias"
git push
echo "✓ Commit 37 hecho"
