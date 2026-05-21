import sys
import os

# Add the workspace to path
sys.path.append(r'c:\Users\LENOVO\OneDrive\Pictures\Desktop\Game_duaxe')

try:
    import config
    from algorithms import get_bfs_path
    
    grid = config.parse_map(config.M4_ART)
    start = config.get_start_pos_player(grid)
    finish = config.get_finish_pos(grid)
    
    path = get_bfs_path(start, finish, grid)
    if path:
        print(f"PATH FOUND! Length: {len(path)}")
    else:
        print("NO PATH FOUND! Map 4 is blocked.")
except Exception as e:
    print(f"ERROR: {e}")
