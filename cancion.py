class Cancion:
    """Representa una canción del catálogo."""

    def __init__(self, id, titulo, artista, duracion):
        """
        Precondición: duracion es un entero >= 0 (segundos).
        """
        self.id = id
        self.titulo = titulo
        self.artista = artista
        self.duracion = duracion  # segundos

    def _formato_duracion(self):
        """
        Devuelve la duración como m:ss o h:mm:ss si supera una hora.
        Complejidad temporal: O(1).
        """
        h = self.duracion // 3600
        m = (self.duracion % 3600) // 60
        s = self.duracion % 60
        if h > 0:
            return f"{h}:{m:02d}:{s:02d}"
        return f"{m}:{s:02d}"

    def __str__(self):
        return f"{self.id} {self.titulo} - {self.artista} ({self._formato_duracion()})"

    def __repr__(self):
        return f"Cancion({self.id!r})"
