#!/bin/bash
# Commit 33 — 14:20 — main.py: bucle de lectura y despacho de comandos
set -e
cd /home/marcos/proyectos/Mango-PEL

cat > main.py << 'PYFILE'
# main.py — Punto de entrada del reproductor ListaSonora
# Uso: python main.py catalogo.csv comandos.txt

import sys
from catalogo import cargar_catalogo
from reproductor import Reproductor


def ejecutar(reproductor, linea):
    """Despacha una línea de comando al método correspondiente del reproductor."""
    partes = linea.strip().split(maxsplit=1)
    if not partes:
        return
    cmd = partes[0].upper()
    args = partes[1] if len(partes) > 1 else ""

    if cmd == "AGREGAR":
        reproductor.cmd_agregar(args.strip())
    elif cmd == "MOSTRAR":
        reproductor.cmd_mostrar()
    elif cmd == "SIGUIENTE":
        reproductor.cmd_siguiente()
    elif cmd == "ANTERIOR":
        reproductor.cmd_anterior()
    elif cmd == "INSERTAR":
        reproductor.cmd_insertar(args.strip())
    elif cmd == "ELIMINAR":
        reproductor.cmd_eliminar()
    elif cmd == "DESHACER":
        reproductor.cmd_deshacer()
    elif cmd == "PEDIR":
        reproductor.cmd_pedir(args.strip())
    elif cmd == "PROCESAR":
        reproductor.cmd_procesar()
    elif cmd == "BUSCAR_ARTISTA":
        reproductor.cmd_buscar_artista(args.strip())
    elif cmd == "DURACION":
        reproductor.cmd_duracion()
    elif cmd == "ORDENAR":
        partes_ord = args.strip().split()
        campo = partes_ord[0] if len(partes_ord) > 0 else ""
        metodo = partes_ord[1] if len(partes_ord) > 1 else "INSERCION"
        reproductor.cmd_ordenar(campo, metodo)
    elif cmd == "IR_A":
        reproductor.cmd_ir_a(args.strip())
    elif cmd == "INVERTIR":
        reproductor.cmd_invertir()
    elif cmd == "HISTORIAL":
        n = int(args.strip()) if args.strip().isdigit() else 0
        reproductor.cmd_historial(n)
    else:
        print(f"Comando desconocido: {cmd}")


def main():
    if len(sys.argv) != 3:
        print("Uso: python main.py catalogo.csv comandos.txt")
        sys.exit(1)

    ruta_catalogo = sys.argv[1]
    ruta_comandos = sys.argv[2]

    catalogo = cargar_catalogo(ruta_catalogo)
    reproductor = Reproductor(catalogo)

    with open(ruta_comandos, encoding='utf-8') as f:
        for linea in f:
            linea = linea.rstrip('\n')
            if not linea.strip():
                continue
            print(f"> {linea}")
            ejecutar(reproductor, linea)


if __name__ == "__main__":
    main()
PYFILE

python3 -m unittest discover -s pruebas -q
git add main.py
git commit -m "Crea main.py con bucle de lectura y despacho de comandos"
git push
echo "✓ Commit 33 hecho"
