#!/bin/bash
# Commit 38 — 17:15 — Verificación final y mensaje de cierre
set -e
cd /home/marcos/proyectos/Mango-PEL

# Última ejecución del Anexo B y todos los tests
python3 main.py datos/catalogo_anexoB.csv datos/comandos_anexoB.txt | diff - datos/esperada_anexoB.txt
python3 -m unittest discover -s pruebas -q

echo "✓ Todo correcto. Proyecto ListaSonora completado."
echo "El repo está en GitHub: MangoOfficialTeam/Mango (rama marcos/lista-doble)"
echo "Para limpiar el directorio local ejecuta: rm -rf /home/marcos/proyectos/Mango-PEL"
