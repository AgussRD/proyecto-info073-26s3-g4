import game
import game

game.reproducir_musica("Miserlou.mp3")
def mostrar_instrucciones(screen, imagenes, tiempo_actual):
    fc = (tiempo_actual // game.RETRASO_CIELO) % len(imagenes["cielo"])
    fi = (tiempo_actual // game.RETRASO_INSTRUCCIONES) % len(imagenes["instrucciones"])
    
    screen.blit(imagenes["cielo"][fc], (0, 0))
    screen.blit(imagenes["instrucciones"][fi], (0, 0))