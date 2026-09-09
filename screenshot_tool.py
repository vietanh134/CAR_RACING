"""
Script tự động chạy game, render từng màn và chụp screenshot.
Chạy: python screenshot_tool.py
"""
import pygame
import sys
import math
import os

# --- Thiết lập đường dẫn ---
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

import config
from config import WALL, START, FINISH, BOMB, WATER, BANANA, SPEED_UP, SLOW_DOWN, TELEPORT, EMPTY, BOT_START

# --- Cấu hình hiển thị ---
WIDTH = 1000
HEIGHT = 750
TILE_SIZE = 25
COLS = 40
ROWS = 30
FPS = 60
UI_OFFSET_Y = 50
OFFSET_X = 0
OFFSET_Y_MAP = 0

SKINS = [
    {"name": "Dua Xe Do", "body": (220, 20, 20), "roof": (150, 0, 0)},
    {"name": "Bao Tap Xanh", "body": (30, 144, 255), "roof": (0, 0, 150)},
    {"name": "Rung Xanh Diu", "body": (50, 205, 50), "roof": (0, 100, 0)},
    {"name": "Tia Chop Vang", "body": (255, 215, 0), "roof": (180, 150, 0)},
    {"name": "Hong Neon", "body": (255, 20, 147), "roof": (150, 0, 100)},
    {"name": "Quai Thu Cam", "body": (255, 69, 0), "roof": (150, 30, 0)}
]

OUTPUT_DIR = os.path.join(SCRIPT_DIR, "tai nguyen", "screenshots")

def draw_grid(screen, grid):
    if not grid: return
    for r in range(ROWS):
        current_cols = len(grid[r])
        for c in range(current_cols):
            val = grid[r][c]
            rect = pygame.Rect(c * TILE_SIZE + OFFSET_X, r * TILE_SIZE + OFFSET_Y_MAP, TILE_SIZE, TILE_SIZE)
            
            if val == WALL:
                color = (220, 20, 20) if (c + r) % 2 == 0 else (240, 240, 240)
                pygame.draw.rect(screen, color, rect)
                pygame.draw.rect(screen, (50, 50, 50), rect, 1)
            elif val == START or val == FINISH:
                pygame.draw.rect(screen, (40, 40, 40), rect)
                sq_size = max(2, TILE_SIZE // 4)
                for sr in range(4):
                    for sc in range(4):
                        if (sr + sc) % 2 == 0:
                            pygame.draw.rect(screen, (220, 220, 220), (rect.x + sc*sq_size, rect.y + sr*sq_size, sq_size, sq_size))
                pygame.draw.rect(screen, (100, 100, 100), rect, 1)
                if val == FINISH:
                    pole_w = max(2, TILE_SIZE // 10)
                    pole_x = rect.centerx - pole_w // 2
                    pole_top = rect.y - TILE_SIZE // 3
                    pygame.draw.rect(screen, (180, 180, 180), (pole_x, pole_top, pole_w, rect.bottom - pole_top))
                    flag_points = [
                        (pole_x + pole_w, pole_top),
                        (pole_x + pole_w + TILE_SIZE//1.5, pole_top + TILE_SIZE//4),
                        (pole_x + pole_w, pole_top + TILE_SIZE//2)
                    ]
                    pygame.draw.polygon(screen, (220, 20, 20), flag_points)
                    pygame.draw.circle(screen, (255, 215, 0), (pole_x + pole_w//2, pole_top), pole_w + 1)
            else:
                pygame.draw.rect(screen, (45, 45, 45), rect)
                if TILE_SIZE > 10:
                    dash_w = TILE_SIZE // 2
                    dash_h = max(1, TILE_SIZE // 10)
                    dash_x = rect.x + (TILE_SIZE - dash_w) // 2
                    dash_y = rect.y + (TILE_SIZE - dash_h) // 2
                    pygame.draw.rect(screen, (70, 70, 70), (dash_x, dash_y, dash_w, dash_h))

            if val == BOMB:
                spike_color = (180, 180, 180)
                spike_w = TILE_SIZE // 6
                spike_h = TILE_SIZE // 3
                for i in range(3):
                    sx = rect.x + (i + 1) * (TILE_SIZE // 4)
                    sy = rect.centery
                    points = [(sx - spike_w, sy + spike_h), (sx, sy - spike_h), (sx + spike_w, sy + spike_h)]
                    pygame.draw.polygon(screen, spike_color, points)
                    pygame.draw.polygon(screen, (50, 50, 50), points, 1)
            elif val == WATER:
                pygame.draw.ellipse(screen, (0, 150, 255), (rect.x+5, rect.y+TILE_SIZE//2, TILE_SIZE-10, TILE_SIZE//2))
            elif val == BANANA:
                pygame.draw.arc(screen, (255, 255, 0), (rect.x+5, rect.y+5, TILE_SIZE-10, TILE_SIZE-10), 0.5, 2.5, 3)
            elif val == SPEED_UP:
                pygame.draw.polygon(screen, (0, 255, 0), [(rect.left+5, rect.bottom-5), (rect.centerx, rect.top+5), (rect.right-5, rect.bottom-5)])
            elif val == SLOW_DOWN:
                pygame.draw.polygon(screen, (255, 0, 0), [(rect.left+5, rect.top+5), (rect.centerx, rect.bottom-5), (rect.right-5, rect.top+5)])
            elif val == TELEPORT:
                pygame.draw.circle(screen, (0, 255, 255), rect.center, TILE_SIZE // 3, 2)
                pygame.draw.circle(screen, (255, 255, 255), rect.center, 2)


def draw_car(screen, r, c, body_c, roof_c, direction="UP", custom_size=None, is_pixel=False):
    size = custom_size if custom_size else TILE_SIZE
    if is_pixel:
        pixel_x, pixel_y = c, r
    else:
        pixel_x = c * TILE_SIZE + OFFSET_X
        pixel_y = r * TILE_SIZE + OFFSET_Y_MAP
    
    car_w, car_h = size, int(size * 1.16)
    car_surf = pygame.Surface((car_w, car_h), pygame.SRCALPHA)
    
    m_w = int(size * 0.5)
    m_h = int(size * 0.85)
    m_x = (car_w - m_w) // 2
    m_y = (car_h - m_h) // 2
    main_rect = pygame.Rect(m_x, m_y, m_w, m_h)
    
    outline = 1 if size < 15 else 2
    pygame.draw.rect(car_surf, (20, 20, 20), main_rect.inflate(outline, outline), border_radius=max(1, int(size*0.15)))
    pygame.draw.rect(car_surf, body_c, main_rect, border_radius=max(1, int(size*0.1)))
    
    pygame.draw.rect(car_surf, (40, 40, 45), (m_x + m_w*0.13, m_y + m_h*0.16, m_w*0.74, m_h*0.24), border_radius=2)
    pygame.draw.rect(car_surf, (40, 40, 45), (m_x + m_w*0.13, m_y + m_h*0.7, m_w*0.74, m_h*0.16), border_radius=1)
    
    pygame.draw.rect(car_surf, body_c, (m_x - int(size*0.12), m_y + m_h*0.2, int(size*0.12), int(size*0.12)), border_radius=1)
    pygame.draw.rect(car_surf, body_c, (m_x + m_w, m_y + m_h*0.2, int(size*0.12), int(size*0.12)), border_radius=1)
    
    pygame.draw.circle(car_surf, (255, 255, 240), (m_x + int(m_w*0.13), m_y + int(m_h*0.08)), int(size*0.08))
    pygame.draw.circle(car_surf, (255, 255, 240), (m_x + int(m_w*0.87), m_y + int(m_h*0.08)), int(size*0.08))
    
    pygame.draw.rect(car_surf, (220, 0, 0), (m_x + m_w*0.06, m_y + m_h*0.95, m_w*0.26, 1))
    pygame.draw.rect(car_surf, (220, 0, 0), (m_x + m_w*0.66, m_y + m_h*0.95, m_w*0.26, 1))
    
    angle = 0
    if direction == "DOWN": angle = 180
    elif direction == "LEFT": angle = 90
    elif direction == "RIGHT": angle = -90
    
    rotated_car = pygame.transform.rotate(car_surf, angle)
    if is_pixel:
        rect = rotated_car.get_rect(center=(pixel_x, pixel_y))
    else:
        rect = rotated_car.get_rect(center=(pixel_x + TILE_SIZE//2, pixel_y + TILE_SIZE//2))
    screen.blit(rotated_car, rect)


def setup_level(grid_data):
    """Tính toán lại TILE_SIZE, OFFSET cho một level cụ thể"""
    global ROWS, COLS, TILE_SIZE, OFFSET_X, OFFSET_Y_MAP
    ROWS = len(grid_data)
    COLS = len(grid_data[0]) if ROWS > 0 else 0
    BOTTOM_MARGIN = 50
    AVAILABLE_HEIGHT = HEIGHT - BOTTOM_MARGIN
    TILE_SIZE = min(WIDTH // COLS, AVAILABLE_HEIGHT // ROWS)
    grid_w = COLS * TILE_SIZE
    grid_h = ROWS * TILE_SIZE
    OFFSET_X = (WIDTH - grid_w) // 2
    OFFSET_Y_MAP = UI_OFFSET_Y + (AVAILABLE_HEIGHT - grid_h) // 2


def find_start_positions(grid):
    positions = []
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == START:
                positions.append((r, c))
    positions.sort()
    return positions


def screenshot_level(screen, font_large, font_small, level_idx, grid_data, filename):
    """Render một màn chơi và chụp screenshot"""
    global ROWS, COLS, TILE_SIZE, OFFSET_X, OFFSET_Y_MAP
    
    grid = [row[:] for row in grid_data]  # Copy
    setup_level(grid)
    
    # Nền đen
    screen.fill((0, 0, 0))
    
    # Vẽ grid
    draw_grid(screen, grid)
    
    # Tìm vị trí start
    starts = find_start_positions(grid)
    if starts:
        # Vẽ xe người chơi (đỏ) ở vị trí start đầu tiên
        draw_car(screen, starts[0][0], starts[0][1], SKINS[0]["body"], SKINS[0]["roof"], "RIGHT")
        
        # Vẽ xe bot ở các vị trí start tiếp theo
        bot_skins = [SKINS[1], SKINS[2], SKINS[3], SKINS[4]]
        for i in range(1, min(len(starts), level_idx + 2)):  # Số bot tăng theo level
            if i - 1 < len(bot_skins):
                draw_car(screen, starts[i % len(starts)][0], starts[i % len(starts)][1],
                         bot_skins[i-1]["body"], bot_skins[i-1]["roof"], "RIGHT")
    
    # Vẽ thanh UI phía trên
    pygame.draw.rect(screen, (20, 20, 20), (0, 0, WIDTH, UI_OFFSET_Y))
    pygame.draw.line(screen, (0, 255, 200), (0, UI_OFFSET_Y), (WIDTH, UI_OFFSET_Y), 2)
    
    level_names = ["HUONG DAN", "LUA CHON", "ME CUNG", "CHUYEN GIA", "THU THACH CUOI"]
    info_str = f"MAN {level_idx+1}/5: {level_names[level_idx]} | CHE DO: TU LAI | HD: Phim Mui ten (Tu lai), [B] BFS, [D] DFS"
    screen.blit(font_small.render(info_str, True, (200, 255, 255)), (20, 10))
    
    pygame.display.flip()
    pygame.image.save(screen, os.path.join(OUTPUT_DIR, filename))
    print(f"  -> Saved: {filename}")


def screenshot_main_menu(screen, font_large, font_small, filename):
    """Render Main Menu và chụp screenshot"""
    # Nền gradient
    for i in range(HEIGHT + UI_OFFSET_Y):
        c = max(0, 30 - i // 20)
        pygame.draw.line(screen, (c, c, c+20), (0, i), (WIDTH, i))
    
    title_img = font_large.render("GIAI DUA XE AI CHAMPIONSHIP", True, (0, 255, 200))
    screen.blit(title_img, (WIDTH//2 - title_img.get_width()//2, 80))

    options = ["BAT DAU CHOI", "CHON MAN CHOI (Hien tai: 1)", "CHON MAU XE (Dua Xe Do)", "THOAT GAME"]
    for i, opt in enumerate(options):
        color = (255, 255, 0) if i == 0 else (200, 200, 200)
        img = font_large.render(opt, True, color)
        rect = img.get_rect(center=(WIDTH//2, 250 + i * 80))
        if i == 0:
            pygame.draw.rect(screen, (50, 50, 70), rect.inflate(30, 10), border_radius=10)
            pygame.draw.rect(screen, (0, 255, 200), rect.inflate(30, 10), 2, border_radius=10)
        screen.blit(img, rect)
    
    pygame.display.flip()
    pygame.image.save(screen, os.path.join(OUTPUT_DIR, filename))
    print(f"  -> Saved: {filename}")


def screenshot_skin_menu(screen, font_large, font_small, filename):
    """Render Skin Selection Menu và chụp screenshot"""
    # Nền gradient
    for i in range(HEIGHT + UI_OFFSET_Y):
        c = max(0, 30 - i // 20)
        pygame.draw.line(screen, (c, c, c+20), (0, i), (WIDTH, i))
    
    header = font_large.render("TU CHINH XE CUA BAN", True, (255, 255, 255))
    screen.blit(header, (WIDTH//2 - header.get_width()//2, 120))
    
    skin = SKINS[0]
    car_center_x, car_center_y = WIDTH // 2, HEIGHT // 2 - 20
    large_size = 150

    # Hiệu ứng sparkle tĩnh
    import random
    random.seed(42)
    for i in range(10):
        angle = (i * 2 * math.pi / 10)
        dist = 110 + 15 * math.sin(i)
        sx = car_center_x + dist * math.cos(angle)
        sy = car_center_y + dist * math.sin(angle)
        size = 4 + 3 * math.sin(i)
        color = (255, 255, 200) if i % 2 == 0 else (255, 255, 255)
        pygame.draw.circle(screen, color, (int(sx), int(sy)), int(size))
        if size > 5:
            pygame.draw.line(screen, color, (sx - size*2, sy), (sx + size*2, sy), 1)
            pygame.draw.line(screen, color, (sx, sy - size*2), (sx, sy + size*2), 1)
    
    draw_car(screen, car_center_y, car_center_x, skin["body"], skin["roof"], "UP", custom_size=large_size, is_pixel=True)
    
    skin_name = font_large.render(f"<  {skin['name']}  >", True, (255, 255, 0))
    screen.blit(skin_name, (WIDTH//2 - skin_name.get_width()//2, 500))
    info = font_small.render("Dung Trai/Phai de doi | Enter de Chon", True, (150, 150, 150))
    screen.blit(info, (WIDTH//2 - info.get_width()//2, 560))

    pygame.display.flip()
    pygame.image.save(screen, os.path.join(OUTPUT_DIR, filename))
    print(f"  -> Saved: {filename}")


def screenshot_level_select(screen, font_large, font_small, filename):
    """Render Level Selection Menu và chụp screenshot"""
    for i in range(HEIGHT + UI_OFFSET_Y):
        c = max(0, 30 - i // 20)
        pygame.draw.line(screen, (c, c, c+20), (0, i), (WIDTH, i))
    
    title_img = font_large.render("GIAI DUA XE AI CHAMPIONSHIP", True, (0, 255, 200))
    screen.blit(title_img, (WIDTH//2 - title_img.get_width()//2, 80))

    header = font_large.render("CHON THU THACH CUA BAN", True, (255, 255, 255))
    screen.blit(header, (WIDTH//2 - header.get_width()//2, 180))
    
    for i in range(6):
        color = (0, 255, 255) if i == 0 else (100, 100, 100)
        box = pygame.Rect(WIDTH//2 - 250 + i*85, 280, 75, 75)
        pygame.draw.rect(screen, color, box, 0 if i == 0 else 2, border_radius=5)
        lvl_name = str(i+1) if i < 5 else "R"
        lvl_txt = font_large.render(lvl_name, True, (0,0,0) if i == 0 else color)
        screen.blit(lvl_txt, (box.centerx - lvl_txt.get_width()//2, box.centery - lvl_txt.get_height()//2))
    
    desc_img = font_small.render("MAN CHOI 1", True, (255, 255, 0))
    screen.blit(desc_img, (WIDTH//2 - desc_img.get_width()//2, 380))
    
    info = font_small.render("Nhan Enter de Chon | Esc de Quay lai", True, (150, 150, 150))
    screen.blit(info, (WIDTH//2 - info.get_width()//2, 450))
    
    pygame.display.flip()
    pygame.image.save(screen, os.path.join(OUTPUT_DIR, filename))
    print(f"  -> Saved: {filename}")


def screenshot_items_legend(screen, font_large, font_small, filename):
    """Render bảng giải thích vật phẩm"""
    screen.fill((20, 20, 30))
    
    title = font_large.render("BANG VAT PHAM TRONG GAME", True, (0, 255, 200))
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 30))

    items_info = [
        ("DINH NHON (Bomb)", BOMB, (255, 80, 80), "Gay choang 3 giay. AI se ne tuyet doi!"),
        ("VUNG NUOC (Water)", WATER, (0, 150, 255), "Gay choang 3 giay khi di qua."),
        ("VO CHUOI (Banana)", BANANA, (255, 255, 0), "Gay choang 3 giay, bay ngau nhien."),
        ("TANG TOC (Speed Up)", SPEED_UP, (0, 255, 0), "Tang toc do xe, uu tien nhat!"),
        ("LAM CHAM (Slow Down)", SLOW_DOWN, (255, 0, 0), "Giam toc do xe dang ke."),
        ("DICH CHUYEN (Teleport)", TELEPORT, (0, 255, 255), "Bay toi truoc 6 o theo huong di."),
    ]
    
    # Tạo TILE_SIZE lớn để vẽ vật phẩm rõ ràng
    global TILE_SIZE, OFFSET_X, OFFSET_Y_MAP
    old_ts = TILE_SIZE
    TILE_SIZE = 50
    
    y_start = 100
    for idx, (name, item_val, color, desc) in enumerate(items_info):
        y = y_start + idx * 100
        
        # Vẽ nền ô
        item_rect = pygame.Rect(80, y, 50, 50)
        pygame.draw.rect(screen, (45, 45, 45), item_rect)
        pygame.draw.rect(screen, (80, 80, 80), item_rect, 1)
        
        # Vẽ vật phẩm
        rect = item_rect
        if item_val == BOMB:
            spike_color = (180, 180, 180)
            spike_w = 50 // 6
            spike_h = 50 // 3
            for i in range(3):
                sx = rect.x + (i + 1) * (50 // 4)
                sy = rect.centery
                points = [(sx - spike_w, sy + spike_h), (sx, sy - spike_h), (sx + spike_w, sy + spike_h)]
                pygame.draw.polygon(screen, spike_color, points)
                pygame.draw.polygon(screen, (50, 50, 50), points, 1)
        elif item_val == WATER:
            pygame.draw.ellipse(screen, (0, 150, 255), (rect.x+5, rect.y+25, 40, 25))
        elif item_val == BANANA:
            pygame.draw.arc(screen, (255, 255, 0), (rect.x+5, rect.y+5, 40, 40), 0.5, 2.5, 4)
        elif item_val == SPEED_UP:
            pygame.draw.polygon(screen, (0, 255, 0), [(rect.left+8, rect.bottom-8), (rect.centerx, rect.top+8), (rect.right-8, rect.bottom-8)])
        elif item_val == SLOW_DOWN:
            pygame.draw.polygon(screen, (255, 0, 0), [(rect.left+8, rect.top+8), (rect.centerx, rect.bottom-8), (rect.right-8, rect.top+8)])
        elif item_val == TELEPORT:
            pygame.draw.circle(screen, (0, 255, 255), rect.center, 16, 3)
            pygame.draw.circle(screen, (255, 255, 255), rect.center, 3)
        
        # Tên vật phẩm
        is_trap = item_val in (BOMB, WATER, BANANA, SLOW_DOWN)
        tag_color = (255, 80, 80) if is_trap else (80, 255, 80)
        tag_text = "[BAY]" if is_trap else "[CO ICH]"
        
        name_surf = font_small.render(name, True, (255, 255, 255))
        screen.blit(name_surf, (150, y + 5))
        
        tag_surf = font_small.render(tag_text, True, tag_color)
        screen.blit(tag_surf, (150 + name_surf.get_width() + 15, y + 5))
        
        desc_surf = font_small.render(desc, True, (180, 180, 180))
        screen.blit(desc_surf, (150, y + 30))
    
    TILE_SIZE = old_ts
    
    pygame.display.flip()
    pygame.image.save(screen, os.path.join(OUTPUT_DIR, filename))
    print(f"  -> Saved: {filename}")


def screenshot_win_screen(screen, font_large, font_small, filename):
    """Render màn hình chiến thắng"""
    # Vẽ nền gameplay giả
    screen.fill((30, 30, 30))
    
    # Overlay
    s = pygame.Surface((WIDTH, HEIGHT + UI_OFFSET_Y))
    s.set_alpha(220)
    s.fill((10, 10, 20))
    screen.blit(s, (0,0))
    
    # Title
    t_img = font_large.render("CHUC MUNG! BAN DA THANG!", True, (0, 255, 200))
    screen.blit(t_img, (WIDTH//2 - t_img.get_width()//2, 150))
    
    options = ["MAN TIEP THEO", "CHOI LAI"]
    for i, opt in enumerate(options):
        color = (255, 255, 255) if i == 0 else (150, 150, 150)
        prefix = ">> " if i == 0 else "   "
        opt_img = font_large.render(prefix + opt, True, color)
        rect = opt_img.get_rect(center=(WIDTH//2, 280 + i * 50))
        if i == 0:
            pygame.draw.rect(screen, (0, 100, 80), rect.inflate(20, 10), border_radius=5)
        screen.blit(opt_img, rect)
    
    pygame.display.flip()
    pygame.image.save(screen, os.path.join(OUTPUT_DIR, filename))
    print(f"  -> Saved: {filename}")


def main():
    pygame.init()
    SCREEN_HEIGHT = HEIGHT + UI_OFFSET_Y
    screen = pygame.display.set_mode((WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Screenshot Tool - Game Dua Xe AI")
    
    font_large = pygame.font.SysFont("Arial", 40, bold=True)
    font_small = pygame.font.SysFont("Arial", 20)
    
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    print("=" * 50)
    print("SCREENSHOT TOOL - Game Dua Xe AI")
    print("=" * 50)
    
    # 1. Main Menu
    print("\n[1/8] Chup Main Menu...")
    screenshot_main_menu(screen, font_large, font_small, "menu_chinh.png")
    
    # 2. Level Selection
    print("[2/8] Chup Level Selection...")
    screenshot_level_select(screen, font_large, font_small, "chon_man.png")
    
    # 3. Skin Selection  
    print("[3/8] Chup Skin Selection...")
    screenshot_skin_menu(screen, font_large, font_small, "chon_xe.png")
    
    # 4-8. Các màn chơi
    level_names = ["man1_huong_dan", "man2_lua_chon", "man3_me_cung", "man4_chuyen_gia", "man5_thu_thach"]
    for i, grid_data in enumerate(config.LEVELS):
        print(f"[{i+4}/8] Chup Man {i+1}...")
        screenshot_level(screen, font_large, font_small, i, grid_data, f"{level_names[i]}.png")
    
    # 9. Items Legend
    print("[9/9] Chup bang vat pham...")
    screenshot_items_legend(screen, font_large, font_small, "vat_pham.png")
    
    # 10. Win Screen
    # print("[10/10] Chup man hinh chien thang...")
    # screenshot_win_screen(screen, font_large, font_small, "chien_thang.png")
    
    print("\n" + "=" * 50)
    print(f"HOAN TAT! Tat ca screenshots da luu tai:")
    print(f"  {OUTPUT_DIR}")
    print("=" * 50)
    
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
