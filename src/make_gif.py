import os
import pygame
import imageio
from board import Board
from patterns import GOSPER_GLIDER_GUN_CELLS, PENTADECATHLON, insert_pattern_from_coords, insert_pattern

CELL_SIZE = 10
GRID_ROWS, GRID_COLS = 60, 80
WIDTH, HEIGHT = GRID_COLS * CELL_SIZE, GRID_ROWS * CELL_SIZE
FPS_DISPLAY = 5  # velocidad simulada en el HUD

def draw_grid(screen, board, generation):
    screen.fill((0, 0, 0))  # fondo negro
    
    # Dibujar celdas
    for row in range(board.rows):
        for col in range(board.cols):
            if board.grid[row][col] == 1:
                rect = pygame.Rect(col*CELL_SIZE, row*CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(screen, (200, 200, 200), rect)
    
    # Dibujar cuadrícula
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, (50, 50, 50), (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, (50, 50, 50), (0, y), (WIDTH, y))

    # HUD
    pygame.font.init()
    font = pygame.font.SysFont("Arial", 20)
    x, y = 10, 10

    # FPS
    fps_text = font.render(f"FPS: {FPS_DISPLAY}", True, (0, 255, 0))
    screen.blit(fps_text, (x, y))
    x += fps_text.get_width() + 20

    # Generación
    gen_text = font.render(f"Generación: {generation}", True, (0, 128, 255))
    screen.blit(gen_text, (x, y))
    x += gen_text.get_width() + 20

    # Células vivas
    alive = sum(sum(row) for row in board.grid)
    alive_text = font.render(f"Vivas: {alive}", True, (255, 0, 0))
    screen.blit(alive_text, (x, y))

def main():
    pygame.init()
    screen = pygame.Surface((WIDTH, HEIGHT))
    board = Board(GRID_ROWS, GRID_COLS)

    # Patrones
    insert_pattern_from_coords(board, GOSPER_GLIDER_GUN_CELLS, 5, 5)
    insert_pattern_from_coords(board, GOSPER_GLIDER_GUN_CELLS, 5, 50)
    insert_pattern_from_coords(board, GOSPER_GLIDER_GUN_CELLS, 5, 25)
    insert_pattern_from_coords(board, GOSPER_GLIDER_GUN_CELLS, 40, 25)
    insert_pattern_from_coords(board, GOSPER_GLIDER_GUN_CELLS, 50, 40)
    
    insert_pattern(board, PENTADECATHLON, 50, 20)
    insert_pattern(board, PENTADECATHLON, 40, 25)
    insert_pattern(board, PENTADECATHLON, 50, 25)

    frames = []
    generations = 100

    for gen in range(1, generations + 1):
        board.update()
        draw_grid(screen, board, gen)
        frame = pygame.surfarray.array3d(screen).swapaxes(0, 1)
        frames.append(frame)

    output_path = os.path.join(os.path.dirname(__file__), "..", "assets", "game.gif")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    imageio.mimsave(output_path, frames, fps=FPS_DISPLAY)

    pygame.quit()
    print(f"GIF guardado en {output_path}")

if __name__ == "__main__":
    main()
