import pygame
import sys
from Escenas.Inicio import MenuScene  

class GameDirector:
    def __init__(self):
        pygame.init()
        self.ANCHO, self.ALTO = 800, 800
        self.screen = pygame.display.set_mode((self.ANCHO, self.ALTO))
        pygame.display.set_caption("Perritos en Fuga - Alpha")
        
        self.reloj = pygame.time.Clock()
        self.FRAMES = 60  
        
        self.scene = MenuScene() 

    def run(self):
        running = True
        while running:
            
            fps_actuales = getattr(self.scene, 'fps_actuales', self.FRAMES)
            dt = self.reloj.tick(fps_actuales) / 1000.0
            
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    running = False
            
            self.scene.process_events(events)
            self.scene.update(dt)
            
            if self.scene.next_scene is not self.scene:
                self.scene = self.scene.next_scene
            
            self.scene.draw(self.screen)
            pygame.display.flip()
            
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    juego = GameDirector()
    juego.run()