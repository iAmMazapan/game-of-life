# Algunos patrones famosos del Juego de la Vida

GLIDER = [
    [0, 1, 0],
    [0, 0, 1],
    [1, 1, 1]
]

BLINKER = [
    [1, 1, 1]
]

PULSAR = [
    [0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,1,1,1,0,0,1,1,1,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,1,0,0,0,1,0,1,0,0,0,1],
    [0,0,1,0,0,0,1,0,1,0,0,0,1],
    [0,0,1,0,0,0,1,0,1,0,0,0,1],
    [0,0,0,1,1,1,0,0,1,1,1,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0]
]

# LWSS (Lightweight spaceship)
LWSS = [
    [0,1,1,1,1],
    [1,0,0,0,1],
    [0,0,0,0,1],
    [1,0,0,1,0]
]

KOKS_GALAXY = [
    [0,1,1,0,0,1,1,0],
    [1,0,0,1,1,0,0,1],
    [1,0,0,0,0,0,0,1],
    [0,1,0,0,0,0,1,0],
    [0,0,1,0,0,1,0,0],
    [1,0,0,0,0,0,0,1],
    [1,0,0,1,1,0,0,1],
    [0,1,1,0,0,1,1,0],
]

PENTADECATHLON = [
    [0,1,1,0,0,0,1,1,0],
    [1,0,0,1,1,1,0,0,1],
    [0,1,1,0,0,0,1,1,0],
]

# Coordenadas del Gosper Glider Gun (x, y)
GOSPER_GLIDER_GUN_CELLS = [
    (1,5),(1,6),(2,5),(2,6),              
    (11,5),(11,6),(11,7),(12,4),(12,8),(13,3),(13,9),(14,3),(14,9),
    (15,6),(16,4),(16,8),(17,5),(17,6),(17,7),(18,6),   
    (21,3),(21,4),(21,5),(22,3),(22,4),(22,5),
    (23,2),(23,6),(25,1),(25,2),(25,6),(25,7),         
    (35,3),(35,4),(36,3),(36,4)                         
]


# Methuselahs
R_PENTOMINO = [(0,1),(0,2),(1,0),(1,1),(2,1)]
DIEHARD = [(0,6),(1,0),(1,1),(2,1),(2,5),(2,6),(2,7)]
ACORN = [(0,1),(1,3),(2,0),(2,1),(2,4),(2,5),(2,6)]

# Puffers (ejemplo simple: puffer train)
PUFFER_TRAIN = [
    (0,0),(0,1),(1,1),(1,2),(2,0),(2,2),(3,1),(3,2),(4,1)
]



def insert_pattern(board, pattern, row, col):
    for i in range(len(pattern)):
        for j in range(len(pattern[0])):
            board.set_cell(row + i, col + j, pattern[i][j])


def insert_pattern_from_coords(board, coords, start_row, start_col):
    for (r, c) in coords:
        if 0 <= start_row + r < board.rows and 0 <= start_col + c < board.cols:
            board.grid[start_row + r][start_col + c] = 1
