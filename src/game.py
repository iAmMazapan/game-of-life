import pygame
import sys
from board import Board
from patterns import GLIDER, BLINKER, PULSAR, insert_pattern, GOSPER_GLIDER_GUN_CELLS, insert_pattern_from_coords, KOKS_GALAXY, PENTADECATHLON

# Configuración
CELL_SIZE = 10
GRID_ROWS, GRID_COLS = 60, 80
WIDTH, HEIGHT = GRID_COLS * CELL_SIZE, GRID_ROWS * CELL_SIZE
FPS = 10

def draw_grid(screen, board):
    # Dibujar celdas
    for row in range(board.rows):
        for col in range(board.cols):
            if board.grid[row][col] == 1:
                rect = pygame.Rect(col*CELL_SIZE, row*CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(screen, (200, 200, 200), rect)  # gris claro
    
    # Dibujar líneas de la cuadrícula
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, (50, 50, 50), (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, (50, 50, 50), (0, y), (WIDTH, y))

def main():
    global FPS
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Juego de la Vida - Conway")
    clock = pygame.time.Clock()

    board = Board(GRID_ROWS, GRID_COLS)

    # Agregar patrones iniciales

    #insert_pattern(board, GLIDER, 5, 5)
    #insert_pattern(board, BLINKER, 10, 10)
    #insert_pattern(board, PULSAR, 20, 20)

    # Agregar Gosper GUn
    insert_pattern_from_coords(board, GOSPER_GLIDER_GUN_CELLS, 5, 5)
    #insert_pattern(board, KOKS_GALAXY, 20, 50)
    insert_pattern(board, PENTADECATHLON, 20, 50)
    
    running = True
    paused = False   # se puede pausar con espacio

    pygame.font.init()
    font = pygame.font.SysFont("Arial", 20)

    generation = 0

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # Pausar/reanudar
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_UP:
                    FPS += 1  # acelerar
                elif event.key == pygame.K_DOWN:
                    FPS = max(1, FPS - 1)  # frenar (mínimo 1)

            # Clic del mouse: alternar celda viva/muerta
            elif event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                row, col = y // CELL_SIZE, x // CELL_SIZE
                if 0 <= row < GRID_ROWS and 0 <= col < GRID_COLS:
                    board.grid[row][col] = 1 - board.grid[row][col]

        if not paused:
            board.update()
            generation += 1

        screen.fill((0, 0, 0))  # fondo negro
        draw_grid(screen, board)

        # ---- HUD ----
        alive = sum(sum(row) for row in board.grid)

        x = 10
        y = 10

        # FPS en verde
        fps_text = font.render(f"FPS: {FPS}", True, (0, 255, 0))
        screen.blit(fps_text, (x, y))
        x += fps_text.get_width() + 20

        # Generación en azul
        gen_text = font.render(f"Generación: {generation}", True, (0, 128, 255))
        screen.blit(gen_text, (x, y))
        x += gen_text.get_width() + 20

        # Células vivas en rojo
        alive_text = font.render(f"Vivas: {alive}", True, (255, 0, 0))
        screen.blit(alive_text, (x, y))



        pygame.display.flip()
        clock.tick(FPS)


        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
