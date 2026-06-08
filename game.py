
class Scene:
    def __init__(self):
        # Por defecto, cada escena se apunta a sí misma.
        # Si este valor cambia a otra escena, el GameData hará el cambio.
        self.next_scene = self

    def process_events(self, events):
        """Maneja las entradas del teclado y mouse."""
        pass

    def update(self, dt):
        """Actualiza la lógica interna de la escena (movimientos, colisiones)."""
        pass

    def draw(self, screen):
        """Dibuja las imágenes y elementos en la pantalla."""
        pass