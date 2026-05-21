import pygame
import sys
import os

sys.path.append(r'c:\Users\LENOVO\OneDrive\Pictures\Desktop\Game_duaxe')

import config
import importlib
importlib.reload(config)

grid = config.LEVELS[3]
rows = len(grid)
cols = len(grid[0])
tile_size = 20
width = cols * tile_size
height = rows * tile_size

pygame.init()
screen = pygame.Surface((width, height))
screen.fill((255, 255, 255))

for r in range(rows):
    for c in range(cols):
        val = grid[r][c]
        rect = pygame.Rect(c * tile_size, r * tile_size, tile_size, tile_size)
        if val == config.WALL:
            pygame.draw.rect(screen, (34, 139, 34), rect)
        elif val == config.START:
            pygame.draw.rect(screen, (0, 200, 0), rect)
        elif val == config.FINISH:
            pygame.draw.rect(screen, (255, 0, 0), rect)
        else:
            pygame.draw.rect(screen, (200, 200, 200), rect, 1)

output_path = r'c:\Users\LENOVO\OneDrive\Pictures\Desktop\Game_duaxe\scratch\map4_render.png'
pygame.image.save(screen, output_path)
print(f"RENDERED Map 4 to {output_path}")
pygame.quit()
