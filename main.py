from flood import FloodFill
from mapreader import MapReader
import copy

def count_reachable(grid, row, col, visited):
    num_rows = len(grid)
    num_cols = len(grid[0])
    
    if (row < 0 or row >= num_rows or 
        col < 0 or col >= num_cols or 
        grid[row][col] != ' ' or 
        (row, col) in visited):
        return 0
    
    visited.add((row, col))
    count = 1  
    count += count_reachable(grid, row - 1, col, visited)  # Up
    count += count_reachable(grid, row, col + 1, visited)  # Right
    count += count_reachable(grid, row + 1, col, visited)  # Down
    count += count_reachable(grid, row, col - 1, visited)  # Left
    
    return count

def main():
    
    file_choice = int(input("Which file would you like to use?\n1) map.txt\n2) waterlimit.txt\n3) badstart.txt\n4) biggermap.txt\nSelect a choice (as a number 1-4): "))
    if file_choice == 1:
        filename = "map.txt"
    elif file_choice == 2:
        filename = "waterlimit.txt"
    elif file_choice == 3:
        filename = "badstart.txt"
    elif file_choice == 4:
        filename = "biggermap.txt"
    else:
        raise ValueError("Must be a number 1-4")
        
    map_reader = MapReader(filename)
    map_reader.print_info()
        
    original_grid = copy.deepcopy(map_reader.grid)
    total_reachable = count_reachable(original_grid, map_reader.start_row, map_reader.start_col, set())

    flood_filler = FloodFill(map_reader.grid, map_reader.water_amount)

    flood_filler.flood(map_reader.start_row, map_reader.start_col)

    for row in flood_filler.grid:
        print(''.join(row))

    if flood_filler.flooded_count == total_reachable:
        print("Flood complete.")
    else:
        print("Flood ran out of water.")

if __name__ == "__main__":
    main()