import sys
import csv
from cancion import Cancion
from reproductor import Reproductor


def cargar_catalogo(ruta_csv):  # lee el CSV y devuelve la lista de canciones
    catalogo = []
    with open(ruta_csv, newline='', encoding='utf-8') as f:
        lector = csv.DictReader(f, delimiter=';')
        for fila in lector:
            catalogo.append(Cancion(fila['id'], fila['titulo'], fila['artista'], int(fila['duracion'])))
    return catalogo


def main():  # punto de entrada, carga el catalogo y ejecuta los comandos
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
