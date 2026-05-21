import collections
import heapq
import random
from config import WALL, BOMB, WATER, BANANA, SPEED_UP, SLOW_DOWN, TELEPORT, EMPTY

# Phân loại vật thể
TRAPS = (BOMB, WATER, BANANA, SLOW_DOWN)
BENEFICIAL = (SPEED_UP, TELEPORT)

def get_cost(grid, r, c, avoid_traps=True):
    """Tính toán chi phí để đi vào ô (r, c)"""
    val = grid[r][c]
    if val == WALL:
        return float('inf')
    if avoid_traps and val in TRAPS:
        return 1000 # Rất cao để tránh tuyệt đối
    if not avoid_traps and val in TRAPS:
        return 50   # Vẫn cao nếu buộc phải đi qua
    if val in BENEFICIAL:
        return 0.1  # Rất thấp để khuyến khích đi qua (nhặt vật phẩm có ích)
    return 1        # Đường trống tiêu chuẩn

def is_valid(r, c, grid, avoid_traps=False):
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    if not (0 <= r < rows and 0 <= c < cols): return False
    if grid[r][c] == WALL: return False
    if avoid_traps and grid[r][c] in TRAPS: return False
    return True

def get_neighbors(r, c, grid, avoid_traps=False, is_dfs=False):
    neighbors = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if is_valid(nr, nc, grid, avoid_traps):
            neighbors.append((nr, nc))
    
    # Ưu tiên các ô có vật phẩm BENEFICIAL
    # Đối với BFS: cho lên đầu list để append vào queue sớm
    # Đối với DFS: cho xuống cuối list để pop() ra sớm
    if is_dfs:
        neighbors.sort(key=lambda p: 0 if grid[p[0]][p[1]] in BENEFICIAL else 1, reverse=True)
    else:
        neighbors.sort(key=lambda p: 0 if grid[p[0]][p[1]] in BENEFICIAL else 1)
    return neighbors

def get_a_star_path(start, goal, grid):
    """Thuật toán A* tối ưu: ưu tiên né bẫy tuyệt đối, nếu không có đường mới đi qua bẫy"""
    # Bước 1: Thử tìm đường né hoàn toàn bẫy
    path = _run_a_star(start, goal, grid, avoid_traps=True)
    if path: return path
    # Bước 2: Nếu không có đường né, chấp nhận đi qua bẫy với chi phí cao
    return _run_a_star(start, goal, grid, avoid_traps=False)

def _run_a_star(start, goal, grid, avoid_traps):
    if not start or not goal: return []
    pq = [(0, start)]
    came_from = {start: None}
    cost_so_far = {start: 0}
    
    while pq:
        _, current = heapq.heappop(pq)
        if current == goal: break
            
        for nxt in get_neighbors(current[0], current[1], grid, avoid_traps):
            new_cost = cost_so_far[current] + get_cost(grid, nxt[0], nxt[1], avoid_traps)
            if nxt not in cost_so_far or new_cost < cost_so_far[nxt]:
                cost_so_far[nxt] = new_cost
                priority = new_cost + abs(nxt[0] - goal[0]) + abs(nxt[1] - goal[1])
                heapq.heappush(pq, (priority, nxt))
                came_from[nxt] = current
                
    if goal not in came_from: return []
    path = []; curr = goal
    while curr is not None and curr != start:
        path.append(curr); curr = came_from[curr]
    path.reverse()
    return path

def get_bfs_path(start, goal, grid):
    # Ưu tiên né bẫy
    path = _run_bfs(start, goal, grid, avoid_traps=True)
    if path: return path
    return _run_bfs(start, goal, grid, avoid_traps=False)

def _run_bfs(start, goal, grid, avoid_traps):
    queue = collections.deque([(start, [start])])
    visited = {start}
    while queue:
        current, path = queue.popleft()
        if current == goal: return path[1:]
        for nxt in get_neighbors(current[0], current[1], grid, avoid_traps):
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, path + [nxt]))
    return []

def get_dfs_path(start, goal, grid):
    path = _run_dfs(start, goal, grid, avoid_traps=True)
    if path: return path
    return _run_dfs(start, goal, grid, avoid_traps=False)

def _run_dfs(start, goal, grid, avoid_traps):
    stack = [(start, [start])]
    visited = set()
    while stack:
        current, path = stack.pop()
        if current == goal: return path[1:]
        if current not in visited:
            visited.add(current)
            for nxt in get_neighbors(current[0], current[1], grid, avoid_traps, is_dfs=True):
                if nxt not in visited:
                    stack.append((nxt, path + [nxt]))
    return []

