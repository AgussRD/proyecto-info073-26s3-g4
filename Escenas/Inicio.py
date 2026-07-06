import game
import game

game.reproducir_musica("Miserlou.mp3")
def mostrar_inicio(screen, imagenes, tiempo_actual):
    fc = (tiempo_actual // game.RETRASO_CIELO) % len(imagenes["cielo"])
    fm = (tiempo_actual // game.RETRASO_MARIPOSA) % len(imagenes["mariposa"])
    
    screen.blit(imagenes["cielo"][fc], (0, 0))
    screen.blit(imagenes["menu"], (0, 0))
    screen.blit(imagenes["mariposa"][fm], (690, 570))
    