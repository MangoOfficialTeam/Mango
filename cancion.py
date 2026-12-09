# cancion.py — Clase Cancion para el reproductor ListaSonora


class Cancion:
    """Representa una canción del catálogo o de la lista de reproducción.

    Atributos:
        id       -- identificador único, p. ej. 'C002'
        titulo   -- nombre de la canción
        artista  -- nombre del artista o grupo
        duracion -- duración en segundos (entero >= 0)
    """

    def __init__(self, id, titulo, artista, duracion):
        self.id = id
        self.titulo = titulo
        self.artista = artista
        self.duracion = duracion  # en segundos
