m1 = """
S-O-O-O-O-O-O-O-F
      | | | |    
O-O-O O O O O O-O
|     | | | |   |
O O-O-O O O O-O O
| |     | |     |
O O O-O-O O-O-O O
| | |           |
O O-O O-O-O-O-O O
|       |        
O-O-O-O O O-O-O-O
      | | |     |
O-O-O-O O-O O-O-O
"""

m2 = """
S-O O-O O-O-O-O-F
  | | | |       |
O O O O O O-O-O O
| | | | | |     |
O O O O-O O O-O O
| | |     | | | |
O O O O-O-O O O O
| | | |     | | |
O O O O O-O O O O
| | | | | | | | |
O O-O O O O-O O O
|     | |     | |
O-O-O-O O-O-O-O O
"""

m3 = """
S-O O-O-O-O O-O-O
  | |     | |   |
O-O O O-O O-O O O
|   | | |     | |
O-O O-O O O-O-O O
  |       |     |
O O-O-O-O O-O O O
|       | | | | |
O O-O-O O O O O O
| |   | | | | | |
O O-O O-O O O O-O
|     |   | |   |
O-O-O-O-O-O O-O-F
"""

m4 = """
S-O-O-O-O-O-O-O-F
  |   | |     |  
O O-O O O O-O-O-O
| | | | | |      
O O O O O-O O-O-O
| | | |     |   |
O O O O O-O-O O-O
| | | | |     |  
O O-O O O O-O-O O
| |   | | |     |
O O O-O O-O O-O O
| | |   |   |   |
O-O O-O-O O-O-O O
"""

m5 = """
S-O-O-O-W-O-O-O-F
  | | |   | |   |
O O O O O O-O-O O
| | | | |       |
O-O O O-W O-P O-B
  | |   | | | |  
O O O O O O O O O
| | | | | | | | |
B O-P O O-O W O O
| |   |   | | | |
O O O-W-O P O O-O
| | |   | | |   |
O W-O P-O W O B-O
"""

def make_maze(text_maze):
    lines = [l for l in text_maze.strip('\n').split('\n')]
    grid_w, grid_h = 40, 30
    out = [['#' for _ in range(grid_w)] for _ in range(grid_h)]
    
    for tr in range(len(lines)):
        for tc in range(len(lines[tr])):
            char = lines[tr][tc]
            if char == ' ': continue
            
            # Map grid coordinates
            # Each cell in the text (tr, tc) maps to a 2x2 or bridge in the output
            r_base = tr * 2 + 2
            c_base = tc * 2 + 2
            
            if r_base >= grid_h - 1 or c_base >= grid_w - 1: continue

            if tr % 2 == 0 and tc % 2 == 0:
                # Node (Room)
                out[r_base][c_base] = out[r_base][c_base+1] = '.'
                out[r_base+1][c_base] = out[r_base+1][c_base+1] = '.'
                if char in 'SFBWP+-T':
                    out[r_base][c_base] = char
            elif tr % 2 == 0 and tc % 2 == 1:
                # Horizontal connection
                if char in '-WPB+-T':
                    out[r_base][c_base] = out[r_base][c_base+1] = '.'
                    out[r_base+1][c_base] = out[r_base+1][c_base+1] = '.'
                    if char in 'WPB+-T':
                        out[r_base][c_base] = char
            elif tr % 2 == 1 and tc % 2 == 0:
                # Vertical connection
                if char in '|WPB+-T':
                    out[r_base][c_base] = out[r_base][c_base+1] = '.'
                    out[r_base+1][c_base] = out[r_base+1][c_base+1] = '.'
                    if char in 'WPB+-T':
                        out[r_base][c_base] = char

    res = []
    for row in out:
        res.append("".join(row))
    return "\n".join(res)

with open("mazes.txt", "w") as f:
    f.write("M1_ART = \"\"\"\n" + make_maze(m1) + "\n\"\"\"\n\n")
    f.write("M2_ART = \"\"\"\n" + make_maze(m2) + "\n\"\"\"\n\n")
    f.write("M3_ART = \"\"\"\n" + make_maze(m3) + "\n\"\"\"\n\n")
    f.write("M4_ART = \"\"\"\n" + make_maze(m4) + "\n\"\"\"\n\n")
    f.write("M5_ART = \"\"\"\n" + make_maze(m5) + "\n\"\"\"\n\n")
