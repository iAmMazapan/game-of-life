class Board:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.grid = [[0 for _ in range(cols)] for _ in range(rows)]

    def set_cell(self, row, col, value):
        if 0 <= row < self.rows and 0 <= col < self.cols:
            self.grid[row][col] = value

    def get_neighbors(self, row, col):
        neighbors = 0
        for i in range(-1, 2):
            for j in range(-1, 2):
                if i == 0 and j == 0:
                    continue
                # Trabajar con cuadriculas infinitas
                r = (row + i) % self.rows   
                c = (col + j) % self.cols
                if 0 <= r < self.rows and 0 <= c < self.cols:
                    neighbors += self.grid[r][c]
        return neighbors

    def update(self):
        new_grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        for row in range(self.rows):
            for col in range(self.cols):
                alive = self.grid[row][col] == 1
                neighbors = self.get_neighbors(row, col)

                if alive and neighbors in (2, 3):
                    new_grid[row][col] = 1
                elif not alive and neighbors == 3:
                    new_grid[row][col] = 1
                else:
                    new_grid[row][col] = 0
        self.grid = new_grid
