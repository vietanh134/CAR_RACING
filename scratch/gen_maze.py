import random

def generate_maze(rows, cols, start_pos=(2, 2), end_pos=None):
    if end_pos is None:
        end_pos = (rows - 3, cols - 3)
    
    grid = [['#' for _ in range(cols)] for _ in range(rows)]
    
    def walk(r, c):
        grid[r][c] = '.'
        dirs = [(0, 2), (0, -2), (2, 0), (-2, 0)]
        random.shuffle(dirs)
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 0 < nr < rows-1 and 0 < nc < cols-1 and grid[nr][nc] == '#':
                grid[r + dr//2][c + dc//2] = '.'
                walk(nr, nc)

    walk(start_pos[0], start_pos[1])
    
    # Ensure start and end are open
    sr, sc = start_pos
    er, ec = end_pos
    grid[sr][sc] = 'S'
    grid[er][ec] = 'F'
    
    # Add some random items
    items = ['B', 'W', 'P', '+', '-']
    for r in range(1, rows-1):
        for c in range(1, cols-1):
            if grid[r][c] == '.' and random.random() < 0.05:
                grid[r][c] = random.choice(items)
                
    return "\n".join("".join(row) for row in grid)

print("MAP 4 (55x42):")
print(generate_maze(42, 55))
print("\nMAP 5 (70x55):")
print(generate_maze(55, 70))
