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

    def __str__(self):
        """Devuelve la canción con el formato 'id titulo - artista (m:ss)'."""
        return f"{self.id} {self.titulo} - {self.artista} ({self._formato_duracion()})"

    def _formato_duracion(self):
        """Convierte los segundos en m:ss, o h:mm:ss si dura más de una hora."""
        horas = self.duracion // 3600
        minutos = (self.duracion % 3600) // 60
        segundos = self.duracion % 60
        if horas > 0:
            return f"{horas}:{minutos:02d}:{segundos:02d}"
        return f"{minutos}:{segundos:02d}"
