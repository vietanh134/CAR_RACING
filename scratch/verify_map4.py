import sys
import os

# Add the workspace to path
sys.path.append(r'c:\Users\LENOVO\OneDrive\Pictures\Desktop\Game_duaxe')

try:
    import config
    
    # Force reload to be sure
    import importlib
    importlib.reload(config)
    
    # Check Map 4 (index 3)
    grid = config.LEVELS[3]
    
    # The user changed a row to have "##########"
    # In the grid, WALL is usually 1 (or whatever constant)
    target_pattern = [config.WALL] * 10
    
    found = False
    for r_idx, row in enumerate(grid):
        # Check for 10 consecutive walls
        consecutive = 0
        for val in row:
            if val == config.WALL:
                consecutive += 1
                if consecutive >= 10:
                    found = True
                    print(f"SUCCESS: Found the user's custom wall pattern at row {r_idx}!")
                    break
            else:
                consecutive = 0
        if found: break
    
    if not found:
        print("FAILURE: Could not find the 10-consecutive-wall pattern in Map 4.")
        # Print a sample row to see what's there
        print(f"Sample row 28: {grid[28]}")
        
except Exception as e:
    print(f"ERROR: {e}")
