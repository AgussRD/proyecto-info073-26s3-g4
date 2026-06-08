import pygame
import os
from game import Scene

class InstructionsScene(Scene):
    def __init__(self):
        super().__init__()
        
        ruta_instrucciones = os.path.join("Assets", "Sprites", "Instrucciones.jpeg")
        
        try:
            self.imagen_instrucciones = pygame.image.load(ruta_instrucciones)
            self.imagen_instrucciones = pygame.transform.scale(self.imagen_instrucciones, (800, 800))
        except pygame.error:
            print(f"Error: No se pudo cargar la imagen en {ruta_instrucciones}")
            self.imagen_instrucciones = None

    def process_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_i:
                    from Escenas.Inicio import MenuScene
                    self.next_scene = MenuScene()

    def update(self, dt):
        pass

    def draw(self, screen):
        if self.imagen_instrucciones:
            screen.blit(self.imagen_instrucciones, (0, 0))
        else:
            # Fondo gris oscuro de seguridad si la imagen no carga
            screen.fill((30, 30, 30))