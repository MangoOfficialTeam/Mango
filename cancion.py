class Cancion:

    def __init__(self, id, titulo, artista, duracion):  # crea la cancion con sus datos
        self.id = id
        self.titulo = titulo
        self.artista = artista
        self.duracion = duracion

    def _formato_duracion(self):  # da la duracion como m:ss, o h:mm:ss si supera una hora
        h = self.duracion // 3600
        m = (self.duracion % 3600) // 60
        s = self.duracion % 60
        if h > 0:
            return f"{h}:{m:02d}:{s:02d}"
        return f"{m}:{s:02d}"

    def __str__(self):  # muestra id, titulo, artista y duracion
        return f"{self.id} {self.titulo} - {self.artista} ({self._formato_duracion()})"

    def __repr__(self):  # representacion corta para depuracion
        return f"Cancion({self.id!r})"
