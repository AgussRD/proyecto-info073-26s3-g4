import os
import pygame

_cancion_actual = None

def reproducir_musica(nombre_archivo):
    global _cancion_actual
    if _cancion_actual == nombre_archivo:
        return
    
   
    ruta = os.path.join("Assets", "Sonidos", nombre_archivo)
    try:
        pygame.mixer.music.stop()
        pygame.mixer.music.load(ruta)
        pygame.mixer.music.play(-1)
        pygame.mixer.music.set_volume(0.5)
        _cancion_actual = nombre_archivo
    except pygame.error as e:
        print(f"[ERROR MÚSICA] No se pudo cargar {nombre_archivo}: {e}")

# Dimensiones y FPS
ANCHO = 800
ALTO = 800
FPS = 60

# Configuración del tablero
FILAS = 15
COLUMNAS = 15

# Estados / Escenas del juego
ESCENA_INICIO = "inicio"
ESCENA_INSTRUCCIONES = "instrucciones"
ESCENA_JUGANDO = "jugando"
ESCENA_DERROTA_CHOQUE = "derrota_choque"
ESCENA_DERROTA_CHOCOLATE = "derrota_chocolate"
ESCENA_VICTORIA_CASA = "victoria_casa"
ESCENA_FINAL_SECRETO = "final_secreto"

# Códigos del tablero
VACIO = 0
OBSTACULO = 1
PERRO = 2
CROQUETA = 3
HUESO = 4
CHOCOLATE = 5
BLUE_BULL = 6
PUERTA_CERRADA = 7
PUERTA_ABIERTA = 8
AUTO = 9

# Mecánicas principales
VIDAS_INICIALES = 3
FRAGMENTOS_PARA_ABRIR = 7
PUNTAJE_CROQUETA = 10
PUNTAJE_HUESO = 20
CASTIGO_CHOCOLATE = 10
CROQUETAS_PARA_CHOCOLATE = 3
PUNTAJE_BLUE_BULL = 60
PUNTAJE_PARA_CORRER = 100
PUNTAJE_AUTO_SECRETO = 260
CANT_CROQUETAS = 3
CANT_OBSTACULOS = 4

# Tiempos y Retrasos (ms)
RETRASO_BASE = 230
RETRASO_MINIMO = 105
AUMENTO_VELOCIDAD_CROQUETA = 12
RETRASO_BLUE_BULL = 340
DURACION_BLUE_BULL = 5500

# Retrasos de animación
RETRASO_CIELO = 420
RETRASO_MARIPOSA = 230
RETRASO_PERRO = 360
RETRASO_INSTRUCCIONES = 650
RETRASO_MAPA = 500
RETRASO_GANASTE = 170

# Posiciones fijas
POS_PUERTA = (7, 7)
POS_INICIAL = (4, 7)

# Límites de zona segura (patio)
MIN_COLUMNA_SEGURA = 1
MAX_COLUMNA_SEGURA = COLUMNAS - 2
MIN_FILA_SEGURA = 2
MAX_FILA_SEGURA = FILAS - 3

# Colores (RGB)
COLOR_TEXTO = (65, 42, 29)
COLOR_TEXTO_CLARO = (255, 244, 210)
COLOR_TEXTO_DAÑO = (255, 185, 185)
COLOR_TEXTO_OK = (255, 238, 175)
COLOR_PANEL = (126, 91, 68)
COLOR_PANEL_OSCURO = (73, 48, 36)
COLOR_NEGRO = (0, 0, 0)
COLOR_HUD_TEXTO = (226, 184, 120)
COLOR_STROKE_TEXTO = (60, 38, 26)
ALPHA_STROKE_TEXTO = 100
ANCHO_STROKE_TEXTO = 5

# Botones del menú principal
BOTON_MENU_JUGAR = pygame.Rect(250, 510, 300, 80)
BOTON_MENU_INSTRUCCIONES = pygame.Rect(210, 620, 380, 85)

# Rutas de recursos
DIR_BASE = os.path.dirname(os.path.abspath(__file__))
DIR_IMAGENES = os.path.join(DIR_BASE, "Assets", "Sprites")
DIR_SONIDOS = os.path.join(DIR_BASE, "Assets", "Sonidos")
DIR_FUENTES = os.path.join(DIR_BASE, "Assets", "fuentes")

# --- FUNCIONES AUXILIARES DE CARGA ---

def crear_placeholder(ancho, alto, color):
    imagen = pygame.Surface((int(ancho), int(alto)), pygame.SRCALPHA)
    imagen.fill(color)
    return imagen

def cargar_fuente(tamano):
    posibles_rutas = [
        os.path.join(DIR_FUENTES, "PixelOperator8-Bold.ttf"),
        os.path.join(DIR_BASE, "PixelOperator8-Bold.ttf")
    ]
    for ruta in posibles_rutas:
        if os.path.exists(ruta):
            return pygame.font.Font(ruta, tamano)
    return pygame.font.SysFont("consolas", tamano, bold=True)

def cargar_png(nombre_archivo, ancho_fb=48, alto_fb=48, color=(255, 0, 255)):
    ruta = os.path.join(DIR_IMAGENES, nombre_archivo)
    if os.path.exists(ruta):
        return pygame.image.load(ruta).convert_alpha()
    return crear_placeholder(ancho_fb, alto_fb, color)

def recortar_transparencia(imagen):
    rect = imagen.get_bounding_rect(min_alpha=1)
    if rect.width == 0 or rect.height == 0: return imagen
    recorte = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    recorte.blit(imagen, (0, 0), rect)
    return recorte

def escalar(imagen, ancho, alto):
    return pygame.transform.scale(imagen, (int(ancho), int(alto)))

def escalar_maximo(imagen, max_ancho, max_alto):
    ancho, alto = imagen.get_size()
    factor = min(max_ancho / ancho, max_alto / alto)
    return escalar(imagen, max(1, int(ancho * factor)), max(1, int(alto * factor)))

def convertir_gris(imagen):
    gris = pygame.Surface(imagen.get_size(), pygame.SRCALPHA)
    for x in range(imagen.get_width()):
        for y in range(imagen.get_height()):
            r, g, b, a = imagen.get_at((x, y))
            luz = int(r * 0.30 + g * 0.59 + b * 0.11)
            gris.set_at((x, y), (luz, luz, luz, a))
    return gris

def orientar(imagen, direccion):
    if direccion == (-1, 0): return pygame.transform.flip(imagen, True, False)
    if direccion == (0, -1): return pygame.transform.rotate(imagen, 90)
    if direccion == (0, 1): return pygame.transform.rotate(imagen, -90)
    return imagen

def cargar_imagenes():
    ancho_celda = ANCHO / COLUMNAS
    alto_celda = ALTO / FILAS
    
    imagenes = {
        "cielo": [
            escalar(cargar_png("sky_1.png", ANCHO, ALTO, (130, 190, 220)), ANCHO, ALTO),
            escalar(cargar_png("sky_2.png", ANCHO, ALTO, (130, 190, 220)), ANCHO, ALTO),
            escalar(cargar_png("sky_3.png", ANCHO, ALTO, (130, 190, 220)), ANCHO, ALTO),
        ],
        "menu": escalar(cargar_png("menu.png", ANCHO, ALTO, (120, 190, 90)), ANCHO, ALTO),
        "instrucciones": [
            escalar(cargar_png("instrucciones_1.PNG", ANCHO, ALTO, (35, 24, 20)), ANCHO, ALTO),
            escalar(cargar_png("instrucciones_2.png", ANCHO, ALTO, (35, 24, 20)), ANCHO, ALTO),
        ],
        "fondo_juego": [
            escalar(cargar_png("map_1.png", ANCHO, ALTO, (108, 178, 84)), ANCHO, ALTO),
            escalar(cargar_png("map_2.png", ANCHO, ALTO, (108, 178, 84)), ANCHO, ALTO),
        ],
        "pantalla_perdiste_arbusto": escalar(cargar_png("perdiste_1.png", ANCHO, ALTO, (35, 24, 35)), ANCHO, ALTO),
        "pantalla_perdiste_electrico": escalar(cargar_png("perdiste_2.png", ANCHO, ALTO, (35, 24, 35)), ANCHO, ALTO),
        "pantalla_ganaste": [
            escalar(cargar_png("ganaste_1.png", ANCHO, ALTO, (116, 76, 79)), ANCHO, ALTO),
            escalar(cargar_png("ganaste_2.png", ANCHO, ALTO, (116, 76, 79)), ANCHO, ALTO),
        ],
        "pantalla_secret": escalar(cargar_png("secret.png", ANCHO, ALTO, (116, 196, 224)), ANCHO, ALTO),
        "mariposa": [
            escalar(recortar_transparencia(cargar_png("butterfly.png", 46, 46, (170, 100, 220))), 46, 46),
            escalar(recortar_transparencia(cargar_png("butterfly_1.png", 46, 46, (170, 100, 220))), 46, 46),
        ],
        "croqueta": escalar_maximo(recortar_transparencia(cargar_png("croqueta.png", 60, 60, (200, 115, 40))), ancho_celda * 0.82, alto_celda * 0.82),
        "hueso": escalar_maximo(recortar_transparencia(cargar_png("bone.png", 60, 60, (245, 235, 205))), ancho_celda * 0.84, alto_celda * 0.84),
        "chocolate": escalar_maximo(recortar_transparencia(cargar_png("chocolate.png", 60, 60, (100, 50, 25))), ancho_celda * 0.84, alto_celda * 0.84),
        "blue_bull": escalar_maximo(recortar_transparencia(cargar_png("blue_bull.png", 70, 70, (40, 90, 230))), ancho_celda * 1.25, alto_celda * 1.25),
        "salida": escalar_maximo(recortar_transparencia(cargar_png("escape.png", 60, 60, (128, 78, 45))), ancho_celda * 1.05, alto_celda * 1.05),
        "arbusto_rosa": escalar_maximo(recortar_transparencia(cargar_png("bush.png", 80, 80, (35, 95, 40))), ancho_celda * 1.25, alto_celda * 1.25),
        "auto": escalar_maximo(recortar_transparencia(cargar_png("car.png", 120, 90, (210, 75, 55))), ancho_celda * 2.85, alto_celda * 2.10),
        "corazon": escalar_maximo(recortar_transparencia(cargar_png("heart.png", 48, 48, (240, 35, 35))), 34, 34),
        "icono": escalar_maximo(recortar_transparencia(cargar_png("icon.png", 128, 64, (30, 25, 20))), 128, 64),
    }

    cabeza_idle = recortar_transparencia(cargar_png("head_idle.png", 58, 65, (40, 35, 30)))
    cabeza_walk = recortar_transparencia(cargar_png("head_walk.png", 58, 65, (40, 35, 30)))
    cabeza_run = recortar_transparencia(cargar_png("head_run.png", 58, 65, (40, 35, 30)))
    cola_idle = recortar_transparencia(cargar_png("back_idle.png", 46, 39, (40, 35, 30)))
    cola_walk = recortar_transparencia(cargar_png("back_walk.png", 58, 65, (40, 35, 30)))
    cola_run = recortar_transparencia(cargar_png("back_run.png", 58, 65, (40, 35, 30)))
    cuerpo_base = recortar_transparencia(cargar_png("body_repeat.png", 32, 32, (45, 40, 36)))

    ancho_h, alto_h = cabeza_idle.get_size()
    cola_idle = escalar(cola_idle, ancho_h * 1.02, alto_h * 0.78)
    cola_walk = escalar(cola_walk, ancho_h * 1.02, alto_h * 0.78)
    cola_run = escalar(cola_run, ancho_h * 1.02, alto_h * 0.78)
    cuerpo_img = escalar(cuerpo_base, ancho_h * 0.96, alto_h * 0.58)

    imagenes["perro"] = {
        "quieto": {"cabeza": cabeza_idle, "cola": cola_idle},
        "camina": {"cabeza": cabeza_walk, "cola": cola_walk},
        "corre": {"cabeza": cabeza_run, "cola": cola_run},
        "cuerpo": cuerpo_img,
    }
    imagenes["salida_gris"] = convertir_gris(imagenes["salida"])
    return imagenes

def iniciar_musica():
    ruta = os.path.join(DIR_SONIDOS, "musica.mp3")
    if not os.path.exists(ruta): return
    try:
        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.load(ruta)
            pygame.mixer.music.set_volume(0.35)
            pygame.mixer.music.play(-1)
    except pygame.error: pass