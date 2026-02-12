class FloodFill:
    def __init__(self, grid, water):
        self.grid = grid  
        self.water = water
        self.flooded_count = 0
        self.num_rows = len(grid)
        self.num_cols = len(grid[0]) if self.num_rows > 0 else 0

    def flood(self, row, col):
        if (row < 0 or row >= self.num_rows or
            col < 0 or col >= self.num_cols or
            self.water <= 0):
            return
        if self.grid[row][col] != ' ':
            return
        
        self.grid[row][col] = '~'
        self.water -= 1
        self.flooded_count += 1

        if self.water > 0:
            self.flood(row - 1, col)    # Up
        if self.water > 0:
            self.flood(row, col + 1)    # Right
        if self.water > 0:
            self.flood(row + 1, col)    # Down
        if self.water > 0:
            self.flood(row, col - 1)    