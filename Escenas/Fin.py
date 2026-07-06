import os
import sys


DIR_ESCENAS = os.path.dirname(os.path.abspath(__file__))
DIR_BASE = os.path.dirname(DIR_ESCENAS)

if DIR_BASE not in sys.path:
    sys.path.insert(0, DIR_BASE)


import game
import pygame

def dibujar_texto_tablero_final(screen, texto, fuente, posicion):
    texto_base = fuente.render(texto, True, game.COLOR_HUD_TEXTO).convert_alpha()
    borde_base = fuente.render(texto, True, game.COLOR_STROKE_TEXTO).convert_alpha()
    borde_base.set_alpha(game.ALPHA_STROKE_TEXTO)
    ancho, alto = texto_base.get_width() + 6, texto_base.get_height() + 6
    superficie = pygame.Surface((ancho, alto), game.pygame.SRCALPHA)
    for dx in (-3, 0, 3):
        for dy in (-3, 0, 3):
            superficie.blit(borde_base, (3 + dx, 3 + dy))
    superficie.blit(texto_base, (3, 3))
    screen.blit(superficie, posicion)

def dibujar_textos_tablero_final(screen, offset_x=0, offset_y=0):
    fuente_r = game.cargar_fuente(24)
    fuente_esc = game.cargar_fuente(21)
    dibujar_texto_tablero_final(screen, "R para reiniciar", fuente_r, (205 + offset_x, 655 + offset_y))
    dibujar_texto_tablero_final(screen, "ESC para volver", fuente_esc, (205 + offset_x, 710 + offset_y))
    dibujar_texto_tablero_final(screen, "al menú", fuente_esc, (205 + offset_x, 737 + offset_y))

def mostrar_derrota_chocolate(screen, imagenes):
    game.reproducir_musica("música para sentirse derrotado sin copyright.mp3")
    screen.blit(imagenes["pantalla_perdiste_arbusto"], (0, 0))
    dibujar_textos_tablero_final(screen)

def mostrar_derrota_choque(screen, imagenes, datos):
    game.reproducir_musica("música para sentirse derrotado sin copyright.mp3")
    ultimo = datos.get("ultimo_evento", "")
    key = "pantalla_perdiste_arbusto" if "arbusto" in ultimo or "obstáculo" in ultimo else "pantalla_perdiste_electrico"
    screen.blit(imagenes[key], (0, 0))
    dibujar_textos_tablero_final(screen)

def mostrar_victoria_casa(screen, imagenes, tiempo_actual):
    game.reproducir_musica("El Show del Perro Salchicha | Piano Cover | Tutorial | Karaoke.mp3")
    fg = (tiempo_actual // game.RETRASO_GANASTE) % len(imagenes["pantalla_ganaste"])
    screen.blit(imagenes["pantalla_ganaste"][fg], (0, 0))
    dibujar_textos_tablero_final(screen, offset_y=-24)

def mostrar_final_secreto(screen, imagenes):
    game.reproducir_musica("El Show del Perro Salchicha | Piano Cover | Tutorial | Karaoke.mp3")
    screen.blit(imagenes["pantalla_secret"], (0, 0))
    dibujar_textos_tablero_final(screen, offset_x=36)