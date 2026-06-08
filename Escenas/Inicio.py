import pygame
import os
# Importamos el molde maestro desde el archivo game.py de la raíz
from game import Scene  

class MenuScene(Scene):
    def __init__(self):
        super().__init__()
        
        ruta_portada = os.path.join("Assets", "Sprites", "portada.jpeg")
        
        try:
            self.imagen_fondo = pygame.image.load(ruta_portada)
            self.imagen_fondo = pygame.transform.scale(self.imagen_fondo, (800, 800))
        except pygame.error:
            # Sistema de seguridad por si la ruta llega a fallar, el juego no se cae
            print(f"Error crítico: No se pudo encontrar la imagen en {ruta_portada}")
            self.imagen_fondo = None

    def process_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                
                if event.key == pygame.K_i:
                    from Escenas.Instrucciones import InstructionsScene
                    self.next_scene = InstructionsScene()
                
                elif event.key == pygame.K_SPACE:
                    from Escenas.Partida import GameplayScene
                    self.next_scene = GameplayScene()

    def update(self, dt):
        pass

    def draw(self, screen):
        if self.imagen_fondo:
            screen.blit(self.imagen_fondo, (0, 0))
        else:
            screen.fill((40, 40, 40))