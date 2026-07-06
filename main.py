import pygame
import game
import os
import sys


DIR_BASE = os.path.dirname(os.path.abspath(__file__))
DIR_ESCENAS = os.path.join(DIR_BASE, "Escenas")
if DIR_ESCENAS not in sys.path:
    sys.path.insert(0, DIR_ESCENAS)


from Escenas import Inicio
from Escenas import Instrucciones
from Escenas import Partida
from Escenas import Fin

def obtener_frame(tiempo_actual, retraso, cantidad_frames):
    return (tiempo_actual // retraso) % cantidad_frames

def renderizar_texto_con_stroke(texto, fuente, color_texto):
    texto_base = fuente.render(texto, True, color_texto).convert_alpha()
    borde_base = fuente.render(texto, True, game.COLOR_STROKE_TEXTO).convert_alpha()
    borde_base.set_alpha(game.ALPHA_STROKE_TEXTO)
    ancho = texto_base.get_width() + game.ANCHO_STROKE_TEXTO * 2
    alto = texto_base.get_height() + game.ANCHO_STROKE_TEXTO * 2
    superficie = pygame.Surface((ancho, alto), pygame.SRCALPHA)
    for dx in range(-game.ANCHO_STROKE_TEXTO, game.ANCHO_STROKE_TEXTO + 1):
        for dy in range(-game.ANCHO_STROKE_TEXTO, game.ANCHO_STROKE_TEXTO + 1):
            if dx * dx + dy * dy <= game.ANCHO_STROKE_TEXTO * game.ANCHO_STROKE_TEXTO:
                superficie.blit(borde_base, (game.ANCHO_STROKE_TEXTO + dx, game.ANCHO_STROKE_TEXTO + dy))
    superficie.blit(texto_base, (game.ANCHO_STROKE_TEXTO, game.ANCHO_STROKE_TEXTO))
    return superficie

def dibujar_texto_pos_sombra(screen, texto, fuente, color, posicion):
    superficie = renderizar_texto_con_stroke(texto, fuente, color)
    screen.blit(superficie, posicion)

def dibujar_texto_tablero_final(screen, texto, fuente, posicion):
    texto_base = fuente.render(texto, True, game.COLOR_HUD_TEXTO).convert_alpha()
    borde_base = fuente.render(texto, True, game.COLOR_STROKE_TEXTO).convert_alpha()
    borde_base.set_alpha(game.ALPHA_STROKE_TEXTO)
    ancho, alto = texto_base.get_width() + 6, texto_base.get_height() + 6
    superficie = pygame.Surface((ancho, alto), pygame.SRCALPHA)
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

def dibujar_centrado(screen, imagen, columna, fila):
    ancho_celda = screen.get_width() / game.COLUMNAS
    alto_celda = screen.get_height() / game.FILAS
    centro_x = columna * ancho_celda + ancho_celda / 2
    centro_y = fila * alto_celda + alto_celda / 2
    screen.blit(imagen, imagen.get_rect(center=(centro_x, centro_y)))

def centro_celda_logico(columna, fila):
    return (columna * (game.ANCHO / game.COLUMNAS) + (game.ANCHO / game.COLUMNAS) / 2, fila * (game.ALTO / game.FILAS) + (game.ALTO / game.FILAS) / 2)


def obtener_centros_y_orientaciones(posiciones_cuerpo, direccion):
    if not posiciones_cuerpo:
        return [], [], (1, 0)
        
    ancho_celda = game.ANCHO / game.COLUMNAS
    alto_celda = game.ALTO / game.FILAS
    
  
    orientaciones = []
    for i in range(len(posiciones_cuerpo)):
        if i == 0:
            if direccion != (0, 0):
                orientaciones.append(direccion)
            elif len(posiciones_cuerpo) > 1:
                dx = posiciones_cuerpo[0][0] - posiciones_cuerpo[1][0]
                dy = posiciones_cuerpo[0][1] - posiciones_cuerpo[1][1]
                orientaciones.append((dx, dy) if (dx != 0 or dy != 0) else (1, 0))
            else:
                orientaciones.append((1, 0))
        else:
            seg_adelante = posiciones_cuerpo[i - 1]
            dx = seg_adelante[0] - posiciones_cuerpo[i][0]
            dy = seg_adelante[1] - posiciones_cuerpo[i][1]
            orientaciones.append((dx, dy) if (dx != 0 or dy != 0) else (1, 0))

   
    separacion_h = ancho_celda * (0.76 if len(posiciones_cuerpo) <= 2 else 0.47)
    separacion_v = alto_celda * (0.76 if len(posiciones_cuerpo) <= 2 else 0.47)
    
    centros = []
    cax, cay = centro_celda_logico(posiciones_cuerpo[0][0], posiciones_cuerpo[0][1])
    centros.append((cax, cay))  
    
    for i in range(1, len(posiciones_cuerpo)):
        dir_x, dir_y = orientaciones[i]
        ant_x, ant_y = centros[i - 1]
        
        extra_back = 0
        offset_back_y = 0
        if i == len(posiciones_cuerpo) - 1:
            if len(posiciones_cuerpo) > 2:
                extra_back = (ancho_celda if dir_x != 0 else alto_celda) * 0.30
                offset_back_y = alto_celda * 0.15
            else:
                offset_back_y = alto_celda * 0.04
                
        if dir_x != 0:
            vx = ant_x - dir_x * (separacion_h + extra_back)
            vy = ant_y + offset_back_y
        else:
            vx = ant_x
            vy = ant_y - dir_y * (separacion_v + extra_back)
            if i == len(posiciones_cuerpo) - 1:
                vx -= dir_y * offset_back_y
                
        centros.append((vx, vy))
        
    return centros, orientaciones, orientaciones[0]

def cabeza_visual_toca_obstaculo(tablero, imagenes, posiciones_cuerpo, direccion, nueva_cabeza):
    if not posiciones_cuerpo: return False
    posiciones_simuladas = [nueva_cabeza] + posiciones_cuerpo[:-1]
    centros, orientaciones, dir_visual = obtener_centros_y_orientaciones(posiciones_simuladas, direccion)
    if not centros: return False
    cabeza_img = game.orientar(imagenes["perro"]["quieto"]["cabeza"], dir_visual)
    cabeza_rect = cabeza_img.get_rect(center=(int(centros[0][0]), int(centros[0][1])))
    hitbox_cabeza = cabeza_rect.inflate(-int(cabeza_rect.width * 0.48), -int(cabeza_rect.height * 0.42))
    hitbox_cabeza.x += int(dir_visual[0] * cabeza_rect.width * 0.10)
    hitbox_cabeza.y += int(dir_visual[1] * cabeza_rect.height * 0.10)
    for f in range(game.FILAS):
        for c in range(game.COLUMNAS):
            if tablero[f][c] == game.OBSTACULO:
                ox, oy = centro_celda_logico(c, f)
                obs_rect = imagenes["arbusto_rosa"].get_rect(center=(int(ox), int(oy)))
                if hitbox_cabeza.colliderect(obs_rect.inflate(-int(obs_rect.width * 0.30), -int(obs_rect.height * 0.30))): return True
    return False

def dibujar_perro(screen, imagenes, posiciones_cuerpo, direccion, anim_perro, rapido=False):
    if not posiciones_cuerpo: return
    estado_anim = "quieto" if direccion == (0, 0) else ("corre" if rapido else ("quieto" if anim_perro == 0 else "camina"))
    centros, orientaciones, _ = obtener_centros_y_orientaciones(posiciones_cuerpo, direccion)
    
    partes = []
    for indice, (x, y) in enumerate(centros):
        if indice == 0: img = imagenes["perro"][estado_anim]["cabeza"]
        elif indice == len(posiciones_cuerpo) - 1: img = imagenes["perro"][estado_anim]["cola"]
        else: img = imagenes["perro"]["cuerpo"]
        partes.append((img, x, y, orientaciones[indice]))
        
    for img, x, y, dir_seg in reversed(partes):
        img_orientada = game.orientar(img, dir_seg)
        screen.blit(img_orientada, img_orientada.get_rect(center=(int(x), int(y))))

def dibujar_hud(screen, imagenes, datos, blue_bull_activo):
    fuente = game.cargar_fuente(30)
    x = 16
    for _ in range(datos["vidas"]):
        screen.blit(imagenes["corazon"], (x, 14))
        x += 38
    dibujar_texto_pos_sombra(screen, f"PUNTAJE: {datos['puntaje']:05d}", fuente, game.COLOR_HUD_TEXTO, (178, 15))
    screen.blit(imagenes["hueso"], (585, 7))
    dibujar_texto_pos_sombra(screen, f"x{datos['fragmentos']}/{game.FRAGMENTOS_PARA_ABRIR}", fuente, game.COLOR_HUD_TEXTO, (640, 16))
    if blue_bull_activo:
        dibujar_texto_pos_sombra(screen, "BLUE BULL", game.cargar_fuente(24), (170, 225, 255), (333, 55))

def refrescar_tablero(screen, tablero, posiciones_cuerpo, imagenes, direccion, anim_perro, datos, tiempo_actual):
    frame_mapa = obtener_frame(tiempo_actual, game.RETRASO_MAPA, len(imagenes["fondo_juego"]))
    screen.blit(imagenes["fondo_juego"][frame_mapa], (0, 0))
    for f in range(game.FILAS):
        for c in range(game.COLUMNAS):
            elem = tablero[f][c]
            if elem == game.OBSTACULO: dibujar_centrado(screen, imagenes["arbusto_rosa"], c, f)
            elif elem == game.CROQUETA: dibujar_centrado(screen, imagenes["croqueta"], c, f)
            elif elem == game.HUESO: dibujar_centrado(screen, imagenes["hueso"], c, f)
            elif elem == game.CHOCOLATE: dibujar_centrado(screen, imagenes["chocolate"], c, f)
            elif elem == game.BLUE_BULL: dibujar_centrado(screen, imagenes["blue_bull"], c, f)
            elif elem == game.PUERTA_CERRADA: dibujar_centrado(screen, imagenes["salida_gris"], c, f)
            elif elem == game.PUERTA_ABIERTA: dibujar_centrado(screen, imagenes["salida"], c, f)
            elif elem == game.AUTO: dibujar_centrado(screen, imagenes["auto"], c, f)
    blue_activo = tiempo_actual < datos["blue_bull_hasta"]
    rapido = blue_activo or datos["puntaje"] >= game.PUNTAJE_PARA_CORRER
    dibujar_perro(screen, imagenes, posiciones_cuerpo, direccion, anim_perro, rapido)
    dibujar_hud(screen, imagenes, datos, blue_activo)
    pygame.display.flip()

def actualizar_apariciones(tablero, datos):
    if datos["fragmentos"] >= game.FRAGMENTOS_PARA_ABRIR: Partida.colocar_puerta(tablero, abierta=True)
    if datos["croquetas"] >= game.CROQUETAS_PARA_CHOCOLATE: datos["chocolate_desbloqueado"] = True
    if datos["puntaje"] >= game.PUNTAJE_BLUE_BULL: datos["blue_desbloqueado"] = True
    if datos["puntaje"] >= game.PUNTAJE_AUTO_SECRETO: datos["auto_desbloqueado"] = True
    if datos["auto_desbloqueado"] and Partida.contar_elemento(tablero, game.AUTO) == 0:
        Partida.aparecer_aleatorio(tablero, game.AUTO, incluir_borde=False)
    if datos["chocolate_desbloqueado"] and Partida.contar_elemento(tablero, game.CHOCOLATE) == 0:
        Partida.aparecer_aleatorio(tablero, game.CHOCOLATE, incluir_borde=False)
    if datos["blue_desbloqueado"] and Partida.contar_elemento(tablero, game.BLUE_BULL) == 0:
        Partida.aparecer_aleatorio(tablero, game.BLUE_BULL, incluir_borde=False)

def avanzar(tablero, posiciones_cuerpo, direccion, datos, tiempo_actual, imagenes):
    dir_col, dir_fila = direccion
    cabeza_col, cabeza_fila = posiciones_cuerpo[0]
    nueva_cabeza = (cabeza_col + dir_col, cabeza_fila + dir_fila)
    nueva_col, nueva_fila = nueva_cabeza
    if not (0 <= nueva_col < game.COLUMNAS and 0 <= nueva_fila < game.FILAS) or Partida.es_zona_electrica(nueva_col, nueva_fila):
        return "derrota_choque", posiciones_cuerpo, datos
    elem = tablero[nueva_fila][nueva_col]
    if elem == game.OBSTACULO:
        if cabeza_visual_toca_obstaculo(tablero, imagenes, posiciones_cuerpo, direccion, nueva_cabeza): return "derrota_choque", posiciones_cuerpo, datos
        return "ok", posiciones_cuerpo, datos
    elif elem == game.PUERTA_CERRADA: return "ok", posiciones_cuerpo, datos
    elif elem == game.PUERTA_ABIERTA: return "victoria_casa", posiciones_cuerpo, datos
    elif elem == game.AUTO: return "final_secreto", posiciones_cuerpo, datos
    crece = False
    resultado = "ok"
    if elem == game.CROQUETA:
        datos["puntaje"] += game.PUNTAJE_CROQUETA
        datos["croquetas"] += 1
        crece = True
        tablero[nueva_fila][nueva_col] = game.PERRO
        Partida.aparecer_aleatorio(tablero, game.CROQUETA, incluir_borde=False)
        if datos["fragmentos"] < game.FRAGMENTOS_PARA_ABRIR and Partida.contar_elemento(tablero, game.HUESO) == 0:
            Partida.aparecer_aleatorio(tablero, game.HUESO, incluir_borde=False)
    elif elem == game.HUESO:
        datos["puntaje"] += game.PUNTAJE_HUESO
        datos["fragmentos"] += 1
        tablero[nueva_fila][nueva_col] = game.PERRO
    elif elem == game.CHOCOLATE:
        datos["puntaje"] = max(0, datos["puntaje"] - game.CASTIGO_CHOCOLATE)
        datos["vidas"] -= 1
        tablero[nueva_fila][nueva_col] = game.PERRO
        if datos["vidas"] <= 0: resultado = "derrota_chocolate"
    elif elem == game.BLUE_BULL:
        datos["blue_bull_hasta"] = tiempo_actual + game.DURACION_BLUE_BULL
        tablero[nueva_fila][nueva_col] = game.PERRO
    actualizar_apariciones(tablero, datos)
    if resultado != "ok": return resultado, posiciones_cuerpo, datos
    Partida.limpiar_perro(tablero, posiciones_cuerpo)
    posiciones_cuerpo = [nueva_cabeza] + posiciones_cuerpo
    if not crece: posiciones_cuerpo.pop()
    Partida.colocar_perro(tablero, posiciones_cuerpo)
    return "ok", posiciones_cuerpo, datos

def reiniciar():
    tablero = [[game.VACIO for _ in range(game.COLUMNAS)] for _ in range(game.FILAS)]
    posiciones_cuerpo = [game.POS_INICIAL, (game.POS_INICIAL[0] - 1, game.POS_INICIAL[1])]
    Partida.colocar_perro(tablero, posiciones_cuerpo)
    Partida.poblar_tablero(tablero)
    return tablero, posiciones_cuerpo, (0, 0), Partida.crear_datos_iniciales()

def cambio_direccion_valido(nueva_dir, dir_act, posiciones_cuerpo):
    if nueva_dir is None or not posiciones_cuerpo: return False
    da = dir_act if dir_act != (0, 0) else ((posiciones_cuerpo[0][0] - posiciones_cuerpo[1][0], posiciones_cuerpo[0][1] - posiciones_cuerpo[1][1]) if len(posiciones_cuerpo) >= 2 else (1, 0))
    if nueva_dir[0] == -da[0] and nueva_dir[1] == -da[1]: return False
    if len(posiciones_cuerpo) >= 2 and (posiciones_cuerpo[0][0] + nueva_dir[0], posiciones_cuerpo[0][1] + nueva_dir[1]) == posiciones_cuerpo[1]: return False
    return True


def actualizar_musica_por_scene(escena):
    ruta_sonidos = os.path.join("Assets", "Sonidos")
    canciones = {
        game.ESCENA_INICIO: "Miserlou.mp3",
        game.ESCENA_INSTRUCCIONES: "Miserlou.mp3",
        game.ESCENA_JUGANDO: "Miserlou.mp3",
        game.ESCENA_DERROTA_CHOQUE: "música para sentirse derrotado sin copyright.mp3",
        game.ESCENA_DERROTA_CHOCOLATE: "música para sentirse derrotado sin copyright.mp3",
        game.ESCENA_VICTORIA_CASA: "El Show del Perro Salchicha | Piano Cover | Tutorial | Karaoke.mp3",
        game.ESCENA_FINAL_SECRETO: "El Show del Perro Salchicha | Piano Cover | Tutorial | Karaoke.mp3"
    }
    archivo = canciones.get(escena)
    if archivo:
        ruta_completa = os.path.join(ruta_sonidos, archivo)
        try:
            pygame.mixer.music.stop()
            pygame.mixer.music.load(ruta_completa)
            pygame.mixer.music.play(-1)
            pygame.mixer.music.set_volume(0.5)
        except pygame.error as e:
            print(f"[ERROR DE AUDIO] No se pudo reproducir {archivo}: {e}")

def main():
    pygame.init()
    try: pygame.mixer.init()
    except pygame.error: pass

    screen = pygame.display.set_mode((game.ANCHO, game.ALTO))
    pygame.display.set_caption("Perros en Fuga")
    reloj = pygame.time.Clock()
    imagenes = game.cargar_imagenes()
    pygame.display.set_icon(imagenes["icono"])

    escena = game.ESCENA_INICIO
    escena_anterior = None
    
    tablero, posiciones_cuerpo, direccion, datos = [], [], (0, 0), {}
    direccion_pendiente = (0, 0)
    tiempo_ultimo_mov = tiempo_ultima_anim = 0
    anim_perro = 0

    running = True

    while running:
        tiempo_actual = pygame.time.get_ticks()

        if escena != escena_anterior:
            actualizar_musica_por_scene(escena)
            escena_anterior = escena

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                running = False

            elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if escena == game.ESCENA_INICIO:
                    if game.BOTON_MENU_JUGAR.collidepoint(evento.pos):
                        tablero, posiciones_cuerpo, direccion, datos = reiniciar()
                        direccion_pendiente = direccion
                        tiempo_ultimo_mov = tiempo_ultima_anim = tiempo_actual
                        escena = game.ESCENA_JUGANDO
                    elif game.BOTON_MENU_INSTRUCCIONES.collidepoint(evento.pos):
                        escena = game.ESCENA_INSTRUCCIONES
                elif escena == game.ESCENA_INSTRUCCIONES:
                    escena = game.ESCENA_INICIO

            elif evento.type == pygame.KEYDOWN:
                if escena == game.ESCENA_INSTRUCCIONES:
                    escena = game.ESCENA_INICIO
                elif escena in (game.ESCENA_DERROTA_CHOQUE, game.ESCENA_DERROTA_CHOCOLATE, game.ESCENA_VICTORIA_CASA, game.ESCENA_FINAL_SECRETO):
                    if evento.key == pygame.K_r:
                        tablero, posiciones_cuerpo, direccion, datos = reiniciar()
                        direccion_pendiente = direccion
                        tiempo_ultimo_mov = tiempo_ultima_anim = tiempo_actual
                        escena = game.ESCENA_JUGANDO
                    elif evento.key == pygame.K_ESCAPE:
                        escena = game.ESCENA_INICIO
                elif escena == game.ESCENA_JUGANDO:
                    nueva_dir = None
                    if evento.key in (pygame.K_w, pygame.K_UP): nueva_dir = (0, -1)
                    elif evento.key in (pygame.K_s, pygame.K_DOWN): nueva_dir = (0, 1)
                    elif evento.key in (pygame.K_a, pygame.K_LEFT): nueva_dir = (-1, 0)
                    elif evento.key in (pygame.K_d, pygame.K_RIGHT): nueva_dir = (1, 0)
                    if cambio_direccion_valido(nueva_dir, direccion, posiciones_cuerpo):
                        direccion_pendiente = nueva_dir

        if escena == game.ESCENA_INICIO:
            Inicio.mostrar_inicio(screen, imagenes, tiempo_actual)
            pygame.display.flip()

        elif escena == game.ESCENA_INSTRUCCIONES:
            Instrucciones.mostrar_instrucciones(screen, imagenes, tiempo_actual)
            pygame.display.flip()

        elif escena == game.ESCENA_JUGANDO:
            if tiempo_actual - tiempo_ultima_anim >= game.RETRASO_PERRO:
                anim_perro = 1 - anim_perro
                tiempo_ultima_anim = tiempo_actual

            retraso = game.RETRASO_BASE - datos["croquetas"] * game.AUMENTO_VELOCIDAD_CROQUETA
            if retraso < game.RETRASO_MINIMO: retraso = game.RETRASO_MINIMO
            if tiempo_actual < datos["blue_bull_hasta"] and retraso < game.RETRASO_BLUE_BULL:
                retraso = game.RETRASO_BLUE_BULL

            if direccion_pendiente != (0, 0) and tiempo_actual - tiempo_ultimo_mov >= retraso:
                if cambio_direccion_valido(direccion_pendiente, direccion, posiciones_cuerpo):
                    direccion = direccion_pendiente
                res, posiciones_cuerpo, datos = avanzar(tablero, posiciones_cuerpo, direccion, datos, tiempo_actual, imagenes)
                tiempo_ultimo_mov = tiempo_actual

                if res == "derrota_choque": escena = game.ESCENA_DERROTA_CHOQUE
                elif res == "derrota_chocolate": escena = game.ESCENA_DERROTA_CHOCOLATE
                elif res == "victoria_casa": escena = game.ESCENA_VICTORIA_CASA
                elif res == "final_secreto": escena = game.ESCENA_FINAL_SECRETO

            if escena == game.ESCENA_JUGANDO:
                refrescar_tablero(screen, tablero, posiciones_cuerpo, imagenes, direccion, anim_perro, datos, tiempo_actual)

        elif escena == game.ESCENA_DERROTA_CHOQUE:
            Fin.mostrar_derrota_choque(screen, imagenes, datos)
            pygame.display.flip()

        elif escena == game.ESCENA_DERROTA_CHOCOLATE:
            Fin.mostrar_derrota_chocolate(screen, imagenes)
            pygame.display.flip()

        elif escena == game.ESCENA_VICTORIA_CASA:
            Fin.mostrar_victoria_casa(screen, imagenes, tiempo_actual)
            pygame.display.flip()

        elif escena == game.ESCENA_FINAL_SECRETO:
            Fin.mostrar_final_secreto(screen, imagenes)
            pygame.display.flip()

        reloj.tick(game.FPS)
    pygame.quit()

if __name__ == "__main__":
    main()