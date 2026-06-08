import pygame
import random
from game import Scene

class GameplayScene(Scene):
    def __init__(self):
        super().__init__()
        
        self.COLUMNAS = 15
        self.FILAS = 15
        self.TAMANO_CASILLA = 750 // self.COLUMNAS  
        self.OFFSET_X = (800 - (self.COLUMNAS * self.TAMANO_CASILLA)) // 2
        self.OFFSET_Y = (800 - (self.FILAS * self.TAMANO_CASILLA)) // 2
        
        self.tablero = [
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        ]
        
        #Inicializar el Perrito
        self.snake = [(7, 7), (7, 8), (7, 9)]
        self.direccion = (0, -1)  
        self.siguiente_direccion = (0, -1)
        
        #Variables de Control de Items y Estado
        self.croquetas_comidas = 0
        self.rojos_comidos = 0
        self.puntuacion = 0
        self.game_over = False
        self.victoria = False  
        
        #Generar Barreras Aleatorias
        self.CANTIDAD_BARRERAS = 8
        self.generar_barreras()
        
        # Generar items del juego sobre tablero
        self.generar_item(1)  # Marrón
        self.generar_item(3)  # Azul
        self.generar_item(4)  # Morado
        
        #Control de velocidad dinámico (FPS locales para los efectos)
        self.fps_originales = 8   
        self.fps_actuales = self.fps_originales
        self.tiempo_efecto_azul = 0.0

    def generar_item(self, tipo_item):
        while True:
            c = random.randint(0, self.COLUMNAS - 1)
            f = random.randint(0, self.FILAS - 1)
            if (c, f) not in self.snake and self.tablero[f][c] == 0:
                self.tablero[f][c] = tipo_item
                break

    def generar_barreras(self):
        for _ in range(self.CANTIDAD_BARRERAS):
            while True:
                c = random.randint(0, self.COLUMNAS - 1)
                f = random.randint(0, self.FILAS - 1)
                
                distancia_a_cabeza = abs(c - 7) + abs(f - 7)
                if distancia_a_cabeza > 2 and self.tablero[f][c] == 0:
                    self.tablero[f][c] = 5
                    break

    def process_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    from Escenas.Inicio import MenuScene
                    self.next_scene = MenuScene()
                
                if self.game_over or self.victoria:
                    if event.key == pygame.K_SPACE:
                        self.__init__()
                    return
                
                # Manejo de cambios de dirección mediante teclas
                if event.key == pygame.K_w and self.direccion != (0, 1):
                    self.siguiente_direccion = (0, -1)
                elif event.key == pygame.K_s and self.direccion != (0, -1):
                    self.siguiente_direccion = (0, 1)
                elif event.key == pygame.K_a and self.direccion != (1, 0):
                    self.siguiente_direccion = (-1, 0)
                elif event.key == pygame.K_d and self.direccion != (-1, 0):
                    self.siguiente_direccion = (1, 0)

    def update(self, dt):
        if self.game_over or self.victoria:
            return

        # Aplicar ralentización dinámicamente si el efecto azul está activo
        if self.tiempo_efecto_azul > 0:
            self.tiempo_efecto_azul -= dt
            self.fps_actuales = 4  
        else:
            self.fps_actuales = self.fps_originales

        self.direccion = self.siguiente_direccion
        cabeza_actual = self.snake[0]
        nueva_cabeza = (cabeza_actual[0] + self.direccion[0], cabeza_actual[1] + self.direccion[1])

        # --- VALIDAR COLISIONES ---
        # 1. Límites físicos de la matriz
        if not (0 <= nueva_cabeza[0] < self.COLUMNAS and 0 <= nueva_cabeza[1] < self.FILAS):
            self.game_over = True
            return

        if nueva_cabeza in self.snake:
            self.game_over = True
            return

        
        objeto_en_celda = self.tablero[nueva_cabeza[1]][nueva_cabeza[0]]

        
        if objeto_en_celda == 5:
            self.game_over = True
            return

        self.snake.insert(0, nueva_cabeza)

        # --- EVENTOS AL PASAR SOBRE ITEMS EN SELF.TABLERO ---
        if objeto_en_celda == 1:  # Croqueta Marrón
            self.puntuacion += 10
            self.croquetas_comidas += 1
            self.tablero[nueva_cabeza[1]][nueva_cabeza[0]] = 0 # Vuelve a ser casilla vacía (0)
            self.generar_item(1) 
            
            if self.croquetas_comidas % 3 == 0 and self.rojos_comidos < 3:
                self.generar_item(2)

        elif objeto_en_celda == 2:  # Especial Rojo
            self.puntuacion += 50
            self.rojos_comidos += 1
            self.tablero[nueva_cabeza[1]][nueva_cabeza[0]] = 0 
            
            if self.rojos_comidos == 3:
                self.generar_item(6) 

        elif objeto_en_celda == 3:  # Blue Bull Azul
            self.puntuacion += 5
            self.tiempo_efecto_azul = 4.0  
            self.tablero[nueva_cabeza[1]][nueva_cabeza[0]] = 0
            self.generar_item(3) 

        elif objeto_en_celda == 4:  # Chocolate Morado
            self.tablero[nueva_cabeza[1]][nueva_cabeza[0]] = 0
            self.generar_item(4) 
            if len(self.snake) > 2:
                self.snake.pop()
                self.snake.pop()
            else:
                self.snake.pop()

        elif objeto_en_celda == 6:  # Puerta de escape
            self.puntuacion += 200
            self.tablero[nueva_cabeza[1]][nueva_cabeza[0]] = 0
            self.victoria = True  
            return

        else:
            self.snake.pop()

    def draw(self, screen):
        screen.fill((20, 20, 25))
        
        # Borde exterior de juego
        pygame.draw.rect(screen, (35, 60, 35), (self.OFFSET_X - 4, self.OFFSET_Y - 4, 
                         self.COLUMNAS * self.TAMANO_CASILLA + 8, self.FILAS * self.TAMANO_CASILLA + 8), 4)
        
        for f in range(self.FILAS):
            for c in range(self.COLUMNAS):
                x = self.OFFSET_X + c * self.TAMANO_CASILLA
                y = self.OFFSET_Y + f * self.TAMANO_CASILLA
                
                # Render cuadrícula bicolor estilo retro
                color_casilla = (55, 110, 65) if (c + f) % 2 == 0 else (50, 100, 60)
                pygame.draw.rect(screen, color_casilla, (x, y, self.TAMANO_CASILLA, self.TAMANO_CASILLA))
                
                # Leemos los valores directamente guardados en tu tablero numérico
                valor_celda = self.tablero[f][c]
                if valor_celda == 1:    # Croqueta Marrón
                    pygame.draw.circle(screen, (139, 69, 19), (x + self.TAMANO_CASILLA//2, y + self.TAMANO_CASILLA//2), self.TAMANO_CASILLA//3)
                elif valor_celda == 2:  # Especial Rojo
                    pygame.draw.circle(screen, (220, 20, 20), (x + self.TAMANO_CASILLA//2, y + self.TAMANO_CASILLA//2), self.TAMANO_CASILLA//2.5)
                elif valor_celda == 3:  # Blue Bull Azul
                    pygame.draw.rect(screen, (30, 144, 255), (x + self.TAMANO_CASILLA//4, y + self.TAMANO_CASILLA//6, self.TAMANO_CASILLA//2, self.TAMANO_CASILLA//1.5))
                elif valor_celda == 4:  # Chocolate Morado
                    pygame.draw.rect(screen, (128, 0, 128), (x + self.TAMANO_CASILLA//4, y + self.TAMANO_CASILLA//4, self.TAMANO_CASILLA//2, self.TAMANO_CASILLA//2))
                elif valor_celda == 5:  # Obstáculo / Barrera Gris
                    pygame.draw.rect(screen, (100, 100, 105), (x + 2, y + 2, self.TAMANO_CASILLA - 4, self.TAMANO_CASILLA - 4))
                    pygame.draw.rect(screen, (70, 70, 75), (x + 2, y + 2, self.TAMANO_CASILLA - 4, self.TAMANO_CASILLA - 4), 2)
                elif valor_celda == 6:  # Puerta de Victoria Amarilla
                    pygame.draw.rect(screen, (240, 200, 20), (x + 1, y + 1, self.TAMANO_CASILLA - 2, self.TAMANO_CASILLA - 2))
                    pygame.draw.circle(screen, (0, 0, 0), (x + self.TAMANO_CASILLA - 10, y + self.TAMANO_CASILLA//2), 3)

        # Cuerpo del Perrito Salchicha
        for i, segmento in enumerate(self.snake):
            x = self.OFFSET_X + segmento[0] * self.TAMANO_CASILLA
            y = self.OFFSET_Y + segmento[1] * self.TAMANO_CASILLA
            color_cuerpo = (75, 40, 10) if i == 0 else (120, 75, 30)
            pygame.draw.rect(screen, color_cuerpo, (x + 2, y + 2, self.TAMANO_CASILLA - 4, self.TAMANO_CASILLA - 4))

        # HUD superior
        font = pygame.font.SysFont(None, 36)
        txt_puntos = font.render(f"PUNTOS: {self.puntuacion}", True, (255, 255, 255))
        screen.blit(txt_puntos, (self.OFFSET_X, 10))
        
        txt_objetivo = font.render(f"ROJOS: {self.rojos_comidos}/3", True, (250, 100, 100))
        screen.blit(txt_objetivo, (self.OFFSET_X + 200, 10))
        
        if self.tiempo_efecto_azul > 0:
            txt_efecto = font.render("RALENTIZADO", True, (30, 144, 255))
            screen.blit(txt_efecto, (800 - self.OFFSET_X - txt_efecto.get_width(), 10))

        # Pantallas de finalización
        if self.game_over:
            self.dibujar_pantalla_final(screen, "¡ATRAPADO!", (255, 50, 50))
        elif self.victoria:
            self.dibujar_pantalla_final(screen, "¡FUGA COMPLETADA!", (50, 255, 50))

    def dibujar_pantalla_final(self, screen, mensaje, color_texto):
        superficie_oscura = pygame.Surface((800, 800), pygame.SRCALPHA)
        superficie_oscura.fill((0, 0, 0, 190))
        screen.blit(superficie_oscura, (0, 0))
        
        font_titulo = pygame.font.SysFont(None, 65)
        font_sub = pygame.font.SysFont(None, 36)
        
        txt_titulo = font_titulo.render(mensaje, True, color_texto)
        txt_restart = font_sub.render("Presiona ESPACIO para reiniciar o ESC para el menú", True, (255, 255, 255))
        
        screen.blit(txt_titulo, (400 - txt_titulo.get_width()//2, 350))
        screen.blit(txt_restart, (400 - txt_restart.get_width()//2, 440))