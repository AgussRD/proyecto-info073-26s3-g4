import random
import game

game.reproducir_musica("Miserlou.mp3")
CELDAS_DECORACION_MAPA = {
    (1, 2), (2, 2), (1, 3), (2, 3), (1, 5), (1, 6), (1, 8), (1, 9),
    (12, 2), (13, 2), (12, 3), (12, 6), (13, 6), (12, 8), (13, 8), (6, 12), (7, 12), (8, 12),
}

def es_zona_electrica(columna, fila):
    if columna < game.MIN_COLUMNA_SEGURA or columna > game.MAX_COLUMNA_SEGURA: return True
    if fila < game.MIN_FILA_SEGURA or fila > game.MAX_FILA_SEGURA: return True
    return False

def cerca_de_obstaculo(tablero, columna, fila, radio=1):
    for dy in range(-radio, radio + 1):
        for dx in range(-radio, radio + 1):
            c, f = columna + dx, fila + dy
            if 0 <= c < game.COLUMNAS and 0 <= f < game.FILAS:
                if tablero[f][c] == game.OBSTACULO: return True
    return False

def celda_vacia_segura(tablero, columna, fila):
    if es_zona_electrica(columna, fila): return False
    if (columna, fila) in CELDAS_DECORACION_MAPA: return False
    if tablero[fila][columna] != game.VACIO: return False
    if cerca_de_obstaculo(tablero, columna, fila, radio=2): return False
    if (columna, fila) == game.POS_INICIAL: return False
    if abs(columna - game.POS_INICIAL[0]) <= 2 and abs(fila - game.POS_INICIAL[1]) <= 2: return False
    if abs(columna - game.POS_PUERTA[0]) <= 2 and abs(fila - game.POS_PUERTA[1]) <= 2: return False
    return True

def aparecer_aleatorio(tablero, id_elem, incluir_borde=True):
    vacios = []
    filas_rango = range(game.FILAS)
    columnas_rango = range(game.COLUMNAS)
    if not incluir_borde:
        filas_rango = range(1, game.FILAS - 1)
        columnas_rango = range(1, game.COLUMNAS - 1)

    for fila in filas_rango:
        for columna in columnas_rango:
            if celda_vacia_segura(tablero, columna, fila):
                vacios.append((columna, fila))
                
    if not vacios: return -1, -1
    columna, fila = random.choice(vacios)
    tablero[fila][columna] = id_elem
    return columna, fila

def contar_elemento(tablero, id_elem):
    return sum(fila.count(id_elem) for fila in tablero)

def limpiar_perro(tablero, posiciones_cuerpo):
    for col, fila in posiciones_cuerpo:
        if 0 <= fila < game.FILAS and 0 <= col < game.COLUMNAS:
            if tablero[fila][col] == game.PERRO: tablero[fila][col] = game.VACIO

def colocar_perro(tablero, posiciones_cuerpo):
    for col, fila in posiciones_cuerpo:
        if 0 <= fila < game.FILAS and 0 <= col < game.COLUMNAS:
            tablero[fila][col] = game.PERRO

def colocar_puerta(tablero, abierta):
    col, fila = game.POS_PUERTA
    tablero[fila][col] = game.PUERTA_CERRADA if not abierta else game.PUERTA_ABIERTA

def poblar_tablero(tablero):
    colocar_puerta(tablero, abierta=False)
    for _ in range(game.CANT_OBSTACULOS):
        aparecer_aleatorio(tablero, game.OBSTACULO, incluir_borde=False)
    for _ in range(game.CANT_CROQUETAS):
        aparecer_aleatorio(tablero, game.CROQUETA, incluir_borde=False)

def crear_datos_iniciales():
    return {
        "puntaje": 0,
        "vidas": game.VIDAS_INICIALES,
        "fragmentos": 0,
        "croquetas": 0,
        "chocolate_desbloqueado": False,
        "blue_desbloqueado": False,
        "auto_desbloqueado": False,
        "blue_bull_hasta": 0,
        "ultimo_evento": "",
    }