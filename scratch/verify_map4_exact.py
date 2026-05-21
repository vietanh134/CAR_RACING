import sys
import os

sys.path.append(r'c:\Users\LENOVO\OneDrive\Pictures\Desktop\Game_duaxe')

try:
    import config
    grid = config.LEVELS[3] # Map 4
    
    # Target: [WALL, WALL, EMPTY, EMPTY, WALL, WALL, WALL, WALL, WALL, WALL, WALL, WALL, WALL, WALL, EMPTY, EMPTY]
    W = config.WALL
    E = config.EMPTY
    target = [W, W, E, E, W, W, W, W, W, W, W, W, W, W, E, E]
    
    found_row = -1
    for r_idx, row in enumerate(grid):
        # Check if target is a sublist of row
        for i in range(len(row) - len(target) + 1):
            if row[i:i+len(target)] == target:
                found_row = r_idx
                break
        if found_row != -1: break
    
    if found_row != -1:
        print(f"CONFIRMED: Your specific custom pattern '##..##########..' was found at row {found_row}!")
    else:
        print("COULD NOT CONFIRM: The specific pattern was not found. Let me check what row 28 looks like...")
        # print first 20 chars of row 28
        print(grid[28][:20])
        
except Exception as e:
    print(f"ERROR: {e}")
