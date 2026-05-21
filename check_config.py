import config
import collections

def check_connectivity(idx):
    grid = config.LEVELS[idx]
    rows = len(grid)
    cols = len(grid[0])
    
    start_pos = None
    goal_pos = None
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == config.START:
                start_pos = (r, c)
            if grid[r][c] == config.FINISH:
                goal_pos = (r, c)
                
    if not start_pos or not goal_pos:
        return False, "Missing Start or Finish"
        
    queue = collections.deque([start_pos])
    visited = {start_pos}
    
    while queue:
        r, c = queue.popleft()
        if (r, c) == goal_pos:
            return True, "Path Found"
            
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] != config.WALL and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append((nr, nc))
                    
    return False, "No Path Found"

for i in range(5):
    res, msg = check_connectivity(i)
    print(f"Level {i+1}: {res} ({msg})")
