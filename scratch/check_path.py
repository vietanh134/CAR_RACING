
import collections
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import LEVELS, ROWS, COLS, START, FINISH, WALL

def check_path_visual(grid, level_name):
    start_pos = None
    finish_pos = []
    
    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c] == START:
                start_pos = (r, c)
            elif grid[r][c] == FINISH:
                finish_pos.append((r, c))
    
    if not start_pos:
        return f"{level_name}: No start found"
    
    queue = collections.deque([start_pos])
    visited = {start_pos}
    path_found = False
    
    while queue:
        r, c = queue.popleft()
        if (r, c) in finish_pos:
            path_found = True
            break
            
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] != WALL and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append((nr, nc))
    
    # Visualization
    print(f"\nSimulation for {level_name}:")
    for r in range(ROWS):
        line = ""
        for c in range(COLS):
            if (r, c) == start_pos:
                line += "S"
            elif (r, c) in finish_pos:
                line += "F"
            elif (r, c) in visited:
                line += "."
            elif grid[r][c] == WALL:
                line += "#"
            else:
                line += " "
        print(line)
        
    return path_found

def run_simulation(level_idx):
    grid = LEVELS[level_idx]
    level_name = f"Level {level_idx + 1}"
    res = check_path_visual(grid, level_name)
    if res:
        print(f"\nSIMULATION SUCCESS: {level_name} has a valid path to the finish line.")
    else:
        print(f"\nSIMULATION FAILED: {level_name} has NO PATH to the finish line.")
    return res

print("--- COMMENCING LEVEL 1 SIMULATION ---")
run_simulation(0)
