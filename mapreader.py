class MapReader:
    
    def __init__(self, filename):
        with open(filename, 'r') as file:

            first_line = file.readline().strip()
            if not first_line:
                raise ValueError("File is empty")
            parts = first_line.split()
            if len(parts) != 2:
                raise ValueError("Invalid starting position line")
            self.start_row, self.start_col = int(parts[0]), int(parts[1])
                
            water_line = file.readline().strip()
            if not water_line.isdigit():
                raise ValueError("Invalid water amount")
            self.water_amount = int(water_line)
                
            self.grid = [list(line.rstrip('\n')) for line in file if line.rstrip('\n')]

            self.num_rows = len(self.grid)
            if self.num_rows < 1:
                raise ValueError("Invalid number of rows")
            self.num_cols = len(self.grid[0])
            if self.num_cols < 1:
                raise ValueError("Invalid number of columns")

            for row in self.grid:
                if len(row) != self.num_cols:
                    raise ValueError("Inconsistent row lengths in map")

            if (self.start_row < 0 or self.start_row >= self.num_rows or 
                self.start_col < 0 or self.start_col >= self.num_cols):
                raise ValueError("Invalid starting position")
                
            if self.grid[self.start_row][self.start_col] != ' ':
                raise ValueError("Invalid starting position")
        
    def print_info(self):
        print(f"Size: {self.num_rows},{self.num_cols}")
        print(f"Starting position: {self.start_row},{self.start_col}")
