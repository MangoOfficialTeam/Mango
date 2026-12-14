import sys
import csv
from cancion import Cancion
from reproductor import Reproductor


def cargar_catalogo(ruta_csv):
    """
    Lee el catálogo desde un CSV con separador ';' y cabecera id;titulo;artista;duracion.
    Devuelve una list de Cancion ordenada por id (orden de lectura del fichero).
    """
    catalogo = []
    with open(ruta_csv, newline='', encoding='utf-8') as f:
        lector = csv.DictReader(f, delimiter=';')
        for fila in lector:
            catalogo.append(Cancion(fila['id'], fila['titulo'], fila['artista'], int(fila['duracion'])))
    return catalogo


def main():
    if len(sys.argv) != 3:
        print(f"Uso: python {sys.argv[0]} catalogo.csv comandos.txt")
        sys.exit(1)

    catalogo = cargar_catalogo(sys.argv[1])
    reproductor = Reproductor(catalogo)

    with open(sys.argv[2], encoding='utf-8') as f:
        for linea in f:
            linea = linea.rstrip('\n')
            if not linea.strip():
                continue
            print(f"> {linea}")
            reproductor.ejecutar(linea)


if __name__ == '__main__':
    main()
