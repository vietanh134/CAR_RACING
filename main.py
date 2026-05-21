import pygame
import sys
import random
import math
import config
# Explicitly import constants that don't change their integer mapping
from config import WALL, START, FINISH, BOMB, WATER, BANANA, SPEED_UP, SLOW_DOWN, TELEPORT, EMPTY, BOT_START

# These will be managed globally in main.py to allow dynamic resizing
WIDTH = 1000
HEIGHT = 750
TILE_SIZE = 25
COLS = 40
ROWS = 30
FPS = 60
UI_OFFSET_Y = 50 
OFFSET_X = 0
OFFSET_Y_MAP = 0

from algorithms import get_bfs_path, get_dfs_path, get_a_star_path

SKINS = [
    {"name": "Dua Xe Do", "body": (220, 20, 20), "roof": (150, 0, 0)},
    {"name": "Bao Tap Xanh", "body": (30, 144, 255), "roof": (0, 0, 150)},
    {"name": "Rung Xanh Diu", "body": (50, 205, 50), "roof": (0, 100, 0)},
    {"name": "Tia Chop Vang", "body": (255, 215, 0), "roof": (180, 150, 0)},
    {"name": "Hong Neon", "body": (255, 20, 147), "roof": (150, 0, 100)},
    {"name": "Quai Thu Cam", "body": (255, 69, 0), "roof": (150, 30, 0)}
]

def draw_grid(screen, grid):
    if not grid: return
    for r in range(ROWS):
        current_cols = len(grid[r])
        for c in range(current_cols):
            val = grid[r][c]
            rect = pygame.Rect(c * TILE_SIZE + OFFSET_X, r * TILE_SIZE + OFFSET_Y_MAP, TILE_SIZE, TILE_SIZE)
            
            if val == WALL:
                # Vẽ tường sọc đỏ trắng (Racing Curbs)
                color = (220, 20, 20) if (c + r) % 2 == 0 else (240, 240, 240)
                pygame.draw.rect(screen, color, rect)
                pygame.draw.rect(screen, (50, 50, 50), rect, 1) # Viền cho sắc nét
            elif val == START or val == FINISH:
                # Vẽ vạch đích/xuất phát sọc caro (Checkered Flag)
                pygame.draw.rect(screen, (40, 40, 40), rect)
                sq_size = max(2, TILE_SIZE // 4)
                for sr in range(4):
                    for sc in range(4):
                        if (sr + sc) % 2 == 0:
                            pygame.draw.rect(screen, (220, 220, 220), (rect.x + sc*sq_size, rect.y + sr*sq_size, sq_size, sq_size))
                pygame.draw.rect(screen, (100, 100, 100), rect, 1)
                
                # Nếu là ô đích (FINISH), cắm thêm cột cờ ở giữa
                if val == FINISH:
                    pole_w = max(2, TILE_SIZE // 10)
                    pole_x = rect.centerx - pole_w // 2
                    # Thân cột cờ cao lên 1 tí (vượt lên trên ô 1 đoạn)
                    pole_top = rect.y - TILE_SIZE // 3
                    pygame.draw.rect(screen, (180, 180, 180), (pole_x, pole_top, pole_w, rect.bottom - pole_top))
                    # Lá cờ màu đỏ hình tam giác bay sang phải
                    flag_points = [
                        (pole_x + pole_w, pole_top),
                        (pole_x + pole_w + TILE_SIZE//1.5, pole_top + TILE_SIZE//4),
                        (pole_x + pole_w, pole_top + TILE_SIZE//2)
                    ]
                    pygame.draw.polygon(screen, (220, 20, 20), flag_points)
                    # Chóp cột cờ cho đẹp
                    pygame.draw.circle(screen, (255, 215, 0), (pole_x + pole_w//2, pole_top), pole_w + 1)
            else:
                # Vẽ đường nhựa (Asphalt)
                pygame.draw.rect(screen, (45, 45, 45), rect)
                # Vẽ vạch kẻ đường đứt đoạn (Dashed line) màu xám mờ
                if TILE_SIZE > 10:
                    dash_w = TILE_SIZE // 2
                    dash_h = max(1, TILE_SIZE // 10)
                    dash_x = rect.x + (TILE_SIZE - dash_w) // 2
                    dash_y = rect.y + (TILE_SIZE - dash_h) // 2
                    pygame.draw.rect(screen, (70, 70, 70), (dash_x, dash_y, dash_w, dash_h))

            # Vẽ các vật phẩm với hiệu ứng sắc nét hơn
            if val == BOMB:
                # Vẽ "Đinh" (Spikes) thay cho Bom
                spike_color = (180, 180, 180)
                spike_w = TILE_SIZE // 6
                spike_h = TILE_SIZE // 3
                # Vẽ 3-4 cái đinh nhọn
                for i in range(3):
                    sx = rect.x + (i + 1) * (TILE_SIZE // 4)
                    sy = rect.centery
                    points = [(sx - spike_w, sy + spike_h), (sx, sy - spike_h), (sx + spike_w, sy + spike_h)]
                    pygame.draw.polygon(screen, spike_color, points)
                    pygame.draw.polygon(screen, (50, 50, 50), points, 1) # Viền cho sắc bén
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
    # Tính toán tọa độ pixel
    if is_pixel:
        pixel_x, pixel_y = c, r
    else:
        pixel_x = c * TILE_SIZE + OFFSET_X
        pixel_y = r * TILE_SIZE + OFFSET_Y_MAP
    
    # Tạo một surface lớn hơn size một chút để vẽ gương chiếu hậu mà không bị cắt
    car_w, car_h = size, int(size * 1.16)
    car_surf = pygame.Surface((car_w, car_h), pygame.SRCALPHA)
    
    m_w = int(size * 0.5)
    m_h = int(size * 0.85)
    m_x = (car_w - m_w) // 2
    m_y = (car_h - m_h) // 2
    main_rect = pygame.Rect(m_x, m_y, m_w, m_h)
    
    # Giảm viền cho ô nhỏ
    outline = 1 if size < 15 else 2
    pygame.draw.rect(car_surf, (20, 20, 20), main_rect.inflate(outline, outline), border_radius=max(1, int(size*0.15)))
    pygame.draw.rect(car_surf, body_c, main_rect, border_radius=max(1, int(size*0.1)))
    
    # Kính
    pygame.draw.rect(car_surf, (40, 40, 45), (m_x + m_w*0.13, m_y + m_h*0.16, m_w*0.74, m_h*0.24), border_radius=2)
    pygame.draw.rect(car_surf, (40, 40, 45), (m_x + m_w*0.13, m_y + m_h*0.7, m_w*0.74, m_h*0.16), border_radius=1)
    
    # Guong
    pygame.draw.rect(car_surf, body_c, (m_x - int(size*0.12), m_y + m_h*0.2, int(size*0.12), int(size*0.12)), border_radius=1)
    pygame.draw.rect(car_surf, body_c, (m_x + m_w, m_y + m_h*0.2, int(size*0.12), int(size*0.12)), border_radius=1)
    
    # Dèn pha
    pygame.draw.circle(car_surf, (255, 255, 240), (m_x + int(m_w*0.13), m_y + int(m_h*0.08)), int(size*0.08))
    pygame.draw.circle(car_surf, (255, 255, 240), (m_x + int(m_w*0.87), m_y + int(m_h*0.08)), int(size*0.08))
    
    # Dèn hậu
    pygame.draw.rect(car_surf, (220, 0, 0), (m_x + m_w*0.06, m_y + m_h*0.95, m_w*0.26, 1))
    pygame.draw.rect(car_surf, (220, 0, 0), (m_x + m_w*0.66, m_y + m_h*0.95, m_w*0.26, 1))
    
    # Xoay theo hướng di chuyển
    angle = 0
    if direction == "DOWN": angle = 180
    elif direction == "LEFT": angle = 90
    elif direction == "RIGHT": angle = -90
    
    rotated_car = pygame.transform.rotate(car_surf, angle)
    # Căn giữa xe vào vị trí pixel_x, pixel_y
    if is_pixel:
        rect = rotated_car.get_rect(center=(pixel_x, pixel_y))
    else:
        rect = rotated_car.get_rect(center=(pixel_x + TILE_SIZE//2, pixel_y + TILE_SIZE//2))
    screen.blit(rotated_car, rect)

def get_direction(old_pos, new_pos, current_dir):
    dr = new_pos[0] - old_pos[0]
    dc = new_pos[1] - old_pos[1]
    if dr == 0 and dc == 0: return current_dir
    if abs(dr) > abs(dc):
        return "DOWN" if dr > 0 else "UP"
    else:
        return "RIGHT" if dc > 0 else "LEFT"

def draw_menu(screen, font, title, options, selected_idx):
    # Overlay mờ toàn màn hình
    s = pygame.Surface((WIDTH, HEIGHT + UI_OFFSET_Y))
    s.set_alpha(220)
    s.fill((10, 10, 20))
    screen.blit(s, (0,0))
    
    # Title
    t_img = font.render(title, True, (0, 255, 200))
    screen.blit(t_img, (WIDTH//2 - t_img.get_width()//2, 150))
    
    # Options
    for i, opt in enumerate(options):
        # Dịch options sang Tiếng Việt
        opt_vn = opt
        if opt == "Next Level": opt_vn = "MAN TIEP THEO"
        elif opt == "Replay": opt_vn = "CHOI LAI"
        elif opt in ("Play Again from Level 1", "Play Again"): opt_vn = "CHOI LAI TU DAU"
        elif opt == "Exit": opt_vn = "THOAT"
        
        # Chuyển văn bản thành hình ảnh (CẦN THIẾT)
        color = (255, 255, 255) if i == selected_idx else (150, 150, 150)
        prefix = ">> " if i == selected_idx else "   "
        opt_img = font.render(prefix + opt_vn, True, color)
        
        rect = opt_img.get_rect(center=(WIDTH//2, 280 + i * 50))
        if i == selected_idx:
            pygame.draw.rect(screen, (0, 100, 80), rect.inflate(20, 10), border_radius=5)
        screen.blit(opt_img, rect)
    return [pygame.Rect(WIDTH//2 - 100, 280 + i * 50 - 20, 200, 40) for i in range(len(options))]

def draw_main_menu(screen, font_l, font_s, selected_main, selected_level, selected_skin, menu_mode):
    # Nền Gradient đơn giản
    for i in range(HEIGHT + UI_OFFSET_Y):
        c = max(0, 30 - i // 20)
        pygame.draw.line(screen, (c, c, c+20), (0, i), (WIDTH, i))
    
    title_img = font_l.render("GIAI DUA XE AI CHAMPIONSHIP", True, (0, 255, 200))
    screen.blit(title_img, (WIDTH//2 - title_img.get_width()//2, 80))

    rects = []
    if menu_mode == "MAIN":
        options = ["BAT DAU CHOI", f"CHON MAN CHOI (Hien tai: {selected_level+1 if selected_level < 5 else 'R'})", f"CHON MAU XE ({SKINS[selected_skin]['name']})", "THOAT GAME"]
        for i, opt in enumerate(options):
            color = (255, 255, 0) if i == selected_main else (200, 200, 200)
            img = font_l.render(opt, True, color)
            rect = img.get_rect(center=(WIDTH//2, 250 + i * 80))
            if i == selected_main:
                pygame.draw.rect(screen, (50, 50, 70), rect.inflate(30, 10), border_radius=10)
                pygame.draw.rect(screen, (0, 255, 200), rect.inflate(30, 10), 2, border_radius=10)
            screen.blit(img, rect)
            rects.append(rect.inflate(30, 10))
            
    elif menu_mode == "LEVEL":
        header = font_l.render("CHON THU THACH CUA BAN", True, (255, 255, 255))
        screen.blit(header, (WIDTH//2 - header.get_width()//2, 180))
        for i in range(6):
            color = (0, 255, 255) if i == selected_level else (100, 100, 100)
            box = pygame.Rect(WIDTH//2 - 250 + i*85, 280, 75, 75)
            pygame.draw.rect(screen, color, box, 0 if i == selected_level else 2, border_radius=5)
            lvl_name = str(i+1) if i < 5 else "R"
            lvl_txt = font_l.render(lvl_name, True, (0,0,0) if i == selected_level else color)
            screen.blit(lvl_txt, (box.centerx - lvl_txt.get_width()//2, box.centery - lvl_txt.get_height()//2))
            rects.append(box)
            
        desc = "MAN NGAU NHIEN (RANDOM)" if selected_level == 5 else f"MAN CHOI {selected_level+1}"
        desc_img = font_s.render(desc, True, (255, 255, 0))
        screen.blit(desc_img, (WIDTH//2 - desc_img.get_width()//2, 380))
        
        info = font_s.render("Nhan Enter de Chon | Esc de Quay lai", True, (150, 150, 150))
        screen.blit(info, (WIDTH//2 - info.get_width()//2, 450))

    elif menu_mode == "SKIN":
        header = font_l.render("TU CHINH XE CUA BAN", True, (255, 255, 255))
        screen.blit(header, (WIDTH//2 - header.get_width()//2, 120))
        
        skin = SKINS[selected_skin]
        car_center_x, car_center_y = WIDTH // 2, HEIGHT // 2 - 20
        large_size = 150 # Làm xe to ra đáng kể
        
        # Hiệu ứng lấp lánh (Sparkles) xung quanh xe
        now = pygame.time.get_ticks()
        for i in range(10):
            # Quỹ đạo tròn xoay quanh xe
            angle = (now / 600.0) + (i * 2 * math.pi / 10)
            dist = 110 + 15 * math.sin(now / 250.0 + i)
            sx = car_center_x + dist * math.cos(angle)
            sy = car_center_y + dist * math.sin(angle)
            
            # Kích thước và độ sáng nhấp nháy
            size = 4 + 3 * math.sin(now / 150.0 + i)
            alpha = int(155 + 100 * math.sin(now / 200.0 + i))
            color = (255, 255, 200) if i % 2 == 0 else (255, 255, 255)
            
            # Vẽ ngôi sao nhỏ
            pygame.draw.circle(screen, color, (int(sx), int(sy)), int(size))
            if size > 5: # Chỉ vẽ tia sáng khi đủ to
                pygame.draw.line(screen, color, (sx - size*2, sy), (sx + size*2, sy), 1)
                pygame.draw.line(screen, color, (sx, sy - size*2), (sx, sy + size*2), 1)

        # Vẽ xe to ở giữa
        draw_car(screen, car_center_y, car_center_x, skin["body"], skin["roof"], "UP", custom_size=large_size, is_pixel=True)
        
        skin_name = font_l.render(f"<  {skin['name']}  >", True, (255, 255, 0))
        screen.blit(skin_name, (WIDTH//2 - skin_name.get_width()//2, 500))
        info = font_s.render("Dung Trai/Phai de doi | Enter de Chon", True, (150, 150, 150))
        screen.blit(info, (WIDTH//2 - info.get_width()//2, 560))
        rects = [pygame.Rect(WIDTH//2-150, 480, 300, 60)]
    
    return rects

    return rects

def main():
    pygame.init()
    SCREEN_HEIGHT = HEIGHT + UI_OFFSET_Y
    screen = pygame.display.set_mode((WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Campaign Racing - Player AI vs Greedy Bots")
    clock = pygame.time.Clock()
    font_large = pygame.font.SysFont("Arial", 40, bold=True)
    font_small = pygame.font.SysFont("Arial", 20)
    
    def load_level(idx, skin_idx, current_mode="MANUAL"):
        import importlib, sys, config
        importlib.reload(config)
        
        is_random_mode = (idx == 5)
        # Nếu chọn chế độ Random, ta chọn ngẫu nhiên một trong 5 màn chơi có sẵn (0-4)
        if is_random_mode: 
            idx = random.randint(0, 4)
            
        # Load grid từ LEVELS đã định nghĩa
        if idx >= len(config.LEVELS): idx = len(config.LEVELS) - 1
        grid = [row[:] for row in config.LEVELS[idx]]
        
        # Số lượng bot tương ứng với level đã chọn
        num_bots = idx + 1 if idx < 5 else 4
        if idx == 0: num_bots = 0
            
        global ROWS, COLS, TILE_SIZE, OFFSET_X, OFFSET_Y_MAP
        ROWS = len(grid)
        COLS = len(grid[0]) if ROWS > 0 else 0
        
        # Để chừa một khoảng trống (margin) ở dưới cùng cho đẹp và không bị cắt
        BOTTOM_MARGIN = 50
        AVAILABLE_HEIGHT = HEIGHT - BOTTOM_MARGIN
        TILE_SIZE = min(WIDTH // COLS, AVAILABLE_HEIGHT // ROWS)
        
        # Tính toán offset để căn giữa map trong vùng khả dụng
        grid_w = COLS * TILE_SIZE
        grid_h = ROWS * TILE_SIZE
        OFFSET_X = (WIDTH - grid_w) // 2
        OFFSET_Y_MAP = UI_OFFSET_Y + (AVAILABLE_HEIGHT - grid_h) // 2
        
        item_types = [BOMB, WATER, BANANA, SPEED_UP, SLOW_DOWN, TELEPORT]
        base_density = 0.01 if idx == 0 else 0.05 + idx * 0.05 
        item_chances = [0.03, 0.03, 0.03, 0.015, 0.02, 0.005] 
        from config import get_finish_pos
        goal_pos = get_finish_pos(grid)
        total_weight = sum(item_chances)
        
        start_r, start_c = 0, 0
        for rr in range(len(grid)):
            for cc in range(len(grid[rr])):
                if grid[rr][cc] == START: start_r, start_c = rr, cc; break
        
        # Tìm đường đi trống (Golden Path)
        from algorithms import get_a_star_path
        golden_path = get_a_star_path((start_r, start_c), goal_pos, grid)
        golden_set = set(golden_path) if golden_path else set()

        # Đối với Màn 1, 2 và 5, xóa sạch các vật phẩm có sẵn trên đường Golden Path (nếu có) để thuật toán né tuyệt đối
        if idx in (0, 1, 4):
            for (gr, gc) in golden_set:
                if grid[gr][gc] not in (START, FINISH, WALL):
                    grid[gr][gc] = EMPTY

        # Đặt vật phẩm ngẫu nhiên né Golden Path
        for r in range(len(grid)):
            for c in range(len(grid[r])):
                if grid[r][c] == EMPTY and (r, c) not in golden_set:
                    if random.random() < base_density:
                        dice = random.random() * total_weight
                        cumulative = 0
                        for i_type, i_chance in zip(item_types, item_chances):
                            cumulative += i_chance
                            if dice < cumulative:
                                grid[r][c] = i_type
                                break

        start_positions = []
        for r in range(len(grid)):
            for c in range(len(grid[r])):
                if grid[r][c] == START:
                    start_positions.append((r, c))
        start_positions.sort()
        if not start_positions: start_positions = [(1, 1)]
        
        player_pos = start_positions[0]
        player_mode = "MANUAL"; player_path = []; player_path_idx = 0
        player_delay = 120; player_stun = 0; player_dir = "RIGHT"; player_last_move = 0
        bots = []
        available_skins = [s for i, s in enumerate(SKINS) if i != skin_idx]
        
        bot_ai_chance = 0.5
        if idx == 1: bot_ai_chance = 0.6
        elif idx == 2: bot_ai_chance = 0.75
        elif idx == 3: bot_ai_chance = 0.90
        elif idx == 4: bot_ai_chance = 1.0
        
        if is_random_mode: bot_ai_chance = 0.8

        for i in range(num_bots):
            bot_pos = start_positions[(i + 1) % len(start_positions)]
            skin = available_skins[i % len(available_skins)]
            if idx >= 3 or is_random_mode: 
                base_bot_delay = int(player_delay * 1.5) 
            else:
                base_bot_delay = player_delay * 2 
            
            bot_delay = base_bot_delay + i*10 
            bots.append({
                "pos": bot_pos, "goal": goal_pos, "delay": bot_delay,
                "base_delay": bot_delay, "last_move": 0, "last_pos": None, "stun": 0, "dir": "RIGHT",
                "body_c": skin["body"], "roof_c": skin["roof"], "ai_chance": bot_ai_chance,
                "path": [], "path_idx": 0
            })
        return grid, player_pos, goal_pos, player_mode, player_path, player_path_idx, player_delay, player_stun, player_dir, player_last_move, bots

    grid, player_pos, goal_pos, player_mode, player_path, player_path_idx, player_delay, player_stun, player_dir, player_last_move, bots = (None,)*11
    game_state = "START_MENU"; running = True; menu_mode = "MAIN"; menu_selected = 0; current_level_idx = 0; selected_skin_idx = 0
    is_paused = False; pause_start_time = 0; menu_options = []; ui_rects = []
    countdown_end_time = 0 
    # Biến cho chuyển động mượt
    player_prev_pos = None; player_move_start = 0

    FPS = 60
    while running:
        now = pygame.time.get_ticks()
        mouse_pos = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            
            # Xử lý tất cả click và phím trong cùng vòng lặp event
            if game_state == "START_MENU":
                choice_idx = -1
                if event.type == pygame.MOUSEBUTTONDOWN:
                    for i, r in enumerate(ui_rects):
                        if r.collidepoint(mouse_pos): choice_idx = i; break
                
                if event.type == pygame.KEYDOWN:
                    if menu_mode == "MAIN":
                        if event.key == pygame.K_UP: menu_selected = (menu_selected - 1) % 4
                        elif event.key == pygame.K_DOWN: menu_selected = (menu_selected + 1) % 4
                        elif event.key == pygame.K_RETURN: choice_idx = menu_selected
                    elif menu_mode == "LEVEL":
                        if event.key == pygame.K_LEFT: current_level_idx = (current_level_idx - 1) % 6
                        elif event.key == pygame.K_RIGHT: current_level_idx = (current_level_idx + 1) % 6
                        elif event.key == pygame.K_RETURN:
                            grid, player_pos, goal_pos, player_mode, player_path, player_path_idx, player_delay, player_stun, player_dir, player_last_move, bots = load_level(current_level_idx, selected_skin_idx)
                            game_state = "PLAYING"; is_paused = False
                            countdown_end_time = now + 3000 # 3 giây đếm ngược
                        elif event.key == pygame.K_ESCAPE: menu_mode = "MAIN"
                    elif menu_mode == "SKIN":
                        if event.key == pygame.K_LEFT: selected_skin_idx = (selected_skin_idx - 1) % len(SKINS)
                        elif event.key == pygame.K_RIGHT: selected_skin_idx = (selected_skin_idx + 1) % len(SKINS)
                        elif event.key == pygame.K_RETURN or event.key == pygame.K_ESCAPE: menu_mode = "MAIN"
                
                if choice_idx != -1:
                    if menu_mode == "MAIN":
                        if choice_idx == 0:
                            grid, player_pos, goal_pos, player_mode, player_path, player_path_idx, player_delay, player_stun, player_dir, player_last_move, bots = load_level(current_level_idx, selected_skin_idx)
                            game_state = "PLAYING"; is_paused = False
                            countdown_end_time = now + 3000
                        elif choice_idx == 1: menu_mode = "LEVEL"
                        elif choice_idx == 2: menu_mode = "SKIN"
                        elif choice_idx == 3: running = False
                    elif menu_mode == "LEVEL":
                        current_level_idx = choice_idx
                        grid, player_pos, goal_pos, player_mode, player_path, player_path_idx, player_delay, player_stun, player_dir, player_last_move, bots = load_level(current_level_idx, selected_skin_idx)
                        game_state = "PLAYING"; is_paused = False
                        countdown_end_time = now + 3000
                    elif menu_mode == "SKIN": menu_mode = "MAIN"

            elif game_state == "PLAYING":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE or event.key == pygame.K_p:
                        is_paused = not is_paused
                        if is_paused: 
                            pause_start_time = now
                            menu_options = ["Tiep tuc choi", "Choi lai", "Ve trang chu"]
                            menu_selected = 0
                        else:
                            dt = now - pause_start_time
                            player_stun += dt; player_last_move += dt
                            if hasattr(main, "last_ai_tick"): main.last_ai_tick += dt
                            for bot in bots: bot["stun"] += dt; bot["last_move"] += dt
                    elif not is_paused:
                        if event.key == pygame.K_b:
                            if player_mode == "BFS": player_mode = "MANUAL"; player_path = []
                            else: player_mode = "BFS"; player_path = get_bfs_path(player_pos, goal_pos, grid); player_path_idx = 0
                        elif event.key == pygame.K_d:
                            if player_mode == "DFS": player_mode = "MANUAL"; player_path = []
                            else: player_mode = "DFS"; player_path = get_dfs_path(player_pos, goal_pos, grid); player_path_idx = 0
                        elif event.key in (pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT): player_mode = "MANUAL"
                    elif is_paused:
                        if event.key == pygame.K_UP: menu_selected = (menu_selected - 1) % len(menu_options)
                        elif event.key == pygame.K_DOWN: menu_selected = (menu_selected + 1) % len(menu_options)
                        elif event.key == pygame.K_RETURN:
                            choice = menu_options[menu_selected]
                            if choice == "Tiep tuc choi": 
                                is_paused = False; dt = now - pause_start_time
                                player_stun += dt; player_last_move += dt
                                if hasattr(main, "last_ai_tick"): main.last_ai_tick += dt
                                for bot in bots: bot["stun"] += dt; bot["last_move"] += dt
                            elif choice == "Choi lai": 
                                grid, player_pos, goal_pos, player_mode, player_path, player_path_idx, player_delay, player_stun, player_dir, player_last_move, bots = load_level(current_level_idx, selected_skin_idx, player_mode)
                                is_paused = False; countdown_end_time = now + 3000
                            elif choice == "Ve trang chu": 
                                game_state = "START_MENU"; menu_mode = "MAIN"; menu_selected = 0
                        elif event.key == pygame.K_ESCAPE: # Press Esc again to resume
                            is_paused = False; dt = now - pause_start_time
                            player_stun += dt; player_last_move += dt
                            if hasattr(main, "last_ai_tick"): main.last_ai_tick += dt
                            for bot in bots: bot["stun"] += dt; bot["last_move"] += dt

                if is_paused and event.type == pygame.MOUSEBUTTONDOWN:
                    for i, r in enumerate(ui_rects):
                        if r.collidepoint(mouse_pos):
                            choice = menu_options[i]
                            if choice == "Tiep tuc choi": 
                                is_paused = False; dt = now - pause_start_time
                                player_stun += dt; player_last_move += dt
                                if hasattr(main, "last_ai_tick"): main.last_ai_tick += dt
                                for bot in bots: bot["stun"] += dt; bot["last_move"] += dt
                            elif choice == "Choi lai": 
                                grid, player_pos, goal_pos, player_mode, player_path, player_path_idx, player_delay, player_stun, player_dir, player_last_move, bots = load_level(current_level_idx, selected_skin_idx, player_mode)
                                is_paused = False
                            elif choice == "Ve trang chu": 
                                game_state = "START_MENU"; menu_mode = "MAIN"; menu_selected = 0
            
            elif game_state in ("WIN", "LOSE", "FINISHED_ALL"):
                choice = None
                if event.type == pygame.MOUSEBUTTONDOWN:
                    for i, r in enumerate(ui_rects):
                        if r.collidepoint(mouse_pos): choice = menu_options[i]; break
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP: menu_selected = (menu_selected - 1) % len(menu_options)
                    elif event.key == pygame.K_DOWN: menu_selected = (menu_selected + 1) % len(menu_options)
                    elif event.key == pygame.K_RETURN: choice = menu_options[menu_selected]
                
                if choice:
                    if choice == "Next Level":
                        current_level_idx += 1
                        if current_level_idx < 5: pass
                        elif current_level_idx == 5: pass
                        else: game_state = "FINISHED_ALL"; menu_options = ["Play Again from Level 1", "Exit"]; menu_selected = 0; choice = None
                        
                        if choice:
                            grid, player_pos, goal_pos, player_mode, player_path, player_path_idx, player_delay, player_stun, player_dir, player_last_move, bots = load_level(current_level_idx, selected_skin_idx, player_mode)
                            game_state = "PLAYING"; is_paused = False; countdown_end_time = now + 3000
                    elif choice in ("Replay", "Play Again from Level 1"):
                        if choice == "Play Again from Level 1": current_level_idx = 0
                        grid, player_pos, goal_pos, player_mode, player_path, player_path_idx, player_delay, player_stun, player_dir, player_last_move, bots = load_level(current_level_idx, selected_skin_idx, player_mode)
                        game_state = "PLAYING"; is_paused = False; countdown_end_time = now + 3000
                    elif choice == "Exit":
                        game_state = "START_MENU"; menu_mode = "MAIN"; menu_selected = 0

        screen.fill((255, 255, 255))
        if game_state == "START_MENU":
            ui_rects = draw_main_menu(screen, font_large, font_small, menu_selected, current_level_idx, selected_skin_idx, menu_mode)
        else:
            if game_state == "PLAYING":
                if not is_paused and now >= countdown_end_time:
                    if now >= player_stun:
                        if player_mode == "MANUAL":
                            if now - player_last_move > player_delay:
                                keys = pygame.key.get_pressed()
                                moved = False; r, c = player_pos; n_pos = player_pos
                                if keys[pygame.K_UP] and r > 0 and grid[r-1][c] != WALL: n_pos = (r-1, c); moved = True
                                elif keys[pygame.K_DOWN] and r < ROWS-1 and grid[r+1][c] != WALL: n_pos = (r+1, c); moved = True
                                elif keys[pygame.K_LEFT] and c > 0 and grid[r][c-1] != WALL: n_pos = (r, c-1); moved = True
                                elif keys[pygame.K_RIGHT] and c < COLS-1 and grid[r][c+1] != WALL: n_pos = (r, c+1); moved = True
                                if moved: 
                                    player_dir = get_direction(player_pos, n_pos, player_dir)
                                    player_prev_pos = player_pos
                                    player_pos = n_pos
                                    player_last_move = now
                                    player_move_start = now
                        else:
                            if not hasattr(main, "last_ai_tick"): main.last_ai_tick = 0
                            auto_delay = int(player_delay * 0.8)
                            if now - main.last_ai_tick > auto_delay:
                                if not player_path or player_path_idx >= len(player_path):
                                    player_path = get_bfs_path(player_pos, goal_pos, grid) if player_mode == "BFS" else get_dfs_path(player_pos, goal_pos, grid); player_path_idx = 0
                                if player_path and player_path_idx < len(player_path):
                                    n_pos = player_path[player_path_idx]
                                    player_dir = get_direction(player_pos, n_pos, player_dir)
                                    player_prev_pos = player_pos
                                    player_pos = n_pos
                                    player_path_idx += 1
                                    main.last_ai_tick = now
                                    player_last_move = now
                                    player_move_start = now
                    pr, pc = player_pos; pval = grid[pr][pc]
                    if pval == FINISH:
                        game_state = "WIN"; menu_options = ["Next Level", "Replay"] if current_level_idx < len(config.LEVELS)-1 else ["Replay"]; menu_selected = 0
                    elif pval in (BOMB, WATER, BANANA):
                        player_stun = now + 3000; grid[pr][pc] = EMPTY; player_path = []
                    elif pval == SPEED_UP: player_delay = max(20, player_delay - 60); grid[pr][pc] = EMPTY
                    elif pval == SLOW_DOWN: player_delay += 200; grid[pr][pc] = EMPTY; player_path = []
                    elif pval == TELEPORT:
                        grid[pr][pc] = EMPTY; dr, dc = ((-1,0) if player_dir=="UP" else (1,0) if player_dir=="DOWN" else (0,-1) if player_dir=="LEFT" else (0,1)); jr, jc = pr + dr*6, pc + dc*6
                        if 0 <= jr < ROWS and 0 <= jc < COLS and grid[jr][jc] != WALL and grid[jr][jc] not in (BOMB, WATER, BANANA): player_pos = (jr, jc); player_path = []
                    for bot in bots:
                        bot["delay"] = bot["base_delay"]

                        if now >= bot["stun"] and now - bot["last_move"] > bot["delay"]:
                            # Bot luon dung A* (thong minh hon, da bi gioi han toc do o tren)
                            if not bot["path"] or bot["path_idx"] >= len(bot["path"]):
                                bot["path"] = get_a_star_path(bot["pos"], goal_pos, grid)
                                bot["path_idx"] = 0
                            
                            if bot["path"] and bot["path_idx"] < len(bot["path"]):
                                next_step = bot["path"][bot["path_idx"]]
                                bot["path_idx"] += 1
                            else:
                                next_step = bot["pos"]
                            
                            bot["dir"] = get_direction(bot["pos"], next_step, bot["dir"]); bot["last_pos"] = bot["pos"]; bot["pos"] = next_step; bot["last_move"] = now
                            br, bc = next_step; bval = grid[br][bc]
                            if bval == FINISH: game_state = "LOSE"; menu_options = ["Replay"]; menu_selected = 0
                            elif bval in (BOMB, WATER, BANANA): 
                                bot["stun"] = now + 2000 # Bot bi choang it hon (2s thay vi 3s)
                                grid[br][bc] = EMPTY; bot["path"] = []
                            elif bval == SPEED_UP: bot["delay"] = max(40, bot["delay"] - 60); grid[br][bc] = EMPTY; bot["path"] = []
                            elif bval == SLOW_DOWN: bot["delay"] += 150; grid[br][bc] = EMPTY; bot["path"] = []
                            elif bval == TELEPORT:
                                grid[br][bc] = EMPTY; drb, dcb = (1 if goal_pos[0]>br else -1 if goal_pos[0]<br else 0), (1 if goal_pos[1]>bc else -1 if goal_pos[1]<bc else 0); jrb, jcb = br+drb*8, bc+dcb*8
                                if 0 <= jrb < ROWS and 0 <= jcb < COLS and grid[jrb][jcb] != WALL: bot["pos"] = (jrb, jcb); bot["path"] = []
            if grid: draw_grid(screen, grid)
            
            if player_mode in ("BFS", "DFS") and player_path:
                dot_size = max(4, TILE_SIZE // 3)
                offset = (TILE_SIZE - dot_size) // 2
                for prr, pcc in player_path[player_path_idx:]:
                    pygame.draw.rect(screen, (255, 120, 120), (pcc * TILE_SIZE + offset + OFFSET_X, prr * TILE_SIZE + offset + OFFSET_Y_MAP, dot_size, dot_size))
            if player_pos:
                skin = SKINS[selected_skin_idx]
                # Tính toán vị trí float để di chuyển mượt
                if player_prev_pos and now - player_move_start < player_delay:
                    progress = (now - player_move_start) / player_delay
                    r_f = player_prev_pos[0] + (player_pos[0] - player_prev_pos[0]) * progress
                    c_f = player_prev_pos[1] + (player_pos[1] - player_prev_pos[1]) * progress
                else:
                    r_f, c_f = player_pos[0], player_pos[1]
                
                if not (now < player_stun and (now // 150) % 2 == 0): 
                    draw_car(screen, r_f, c_f, skin["body"], skin["roof"], player_dir)
            
            for bot in bots:
                # Tính toán vị trí float cho bot
                if bot["last_pos"] and now - bot["last_move"] < bot["delay"]:
                    progress_b = (now - bot["last_move"]) / bot["delay"]
                    rb_f = bot["last_pos"][0] + (bot["pos"][0] - bot["last_pos"][0]) * progress_b
                    cb_f = bot["last_pos"][1] + (bot["pos"][1] - bot["last_pos"][1]) * progress_b
                else:
                    rb_f, cb_f = bot["pos"][0], bot["pos"][1]
                
                if not (now < bot["stun"] and (now // 150) % 2 == 0): 
                    draw_car(screen, rb_f, cb_f, bot["body_c"], bot["roof_c"], bot["dir"])
            ui_top = 0; pygame.draw.rect(screen, (20, 20, 20), (0, ui_top, WIDTH, UI_OFFSET_Y)); pygame.draw.line(screen, (0, 255, 200), (0, UI_OFFSET_Y), (WIDTH, UI_OFFSET_Y), 2)
            status_text = " [BI CHOANG!] " if now < player_stun else ""
            mode_vn = player_mode if player_mode != "MANUAL" else "TU LAI"
            info_str = f"MAN: {current_level_idx+1}/5 | CHE DO: {mode_vn}{status_text} | HD: Phim Mui ten (Tu lai), Phim [B] (BFS AI), [D] (DFS AI)"
            screen.blit(font_small.render(info_str, True, (200, 255, 255)), (20, ui_top + 10))
            if game_state == "WIN": ui_rects = draw_menu(screen, font_large, "CHUC MUNG! BAN DA THANG!", menu_options, menu_selected)
            elif game_state == "LOSE": ui_rects = draw_menu(screen, font_large, "BOT DA THANG! BAN THUA ROI!", menu_options, menu_selected)
            elif game_state == "FINISHED_ALL": ui_rects = draw_menu(screen, font_large, "DA HOAN THANH TAT CA THU THACH!", menu_options, menu_selected)
            
            if game_state == "PLAYING" and is_paused:
                s = pygame.Surface((WIDTH, HEIGHT + UI_OFFSET_Y))
                s.set_alpha(180)
                s.fill((0, 0, 0))
                screen.blit(s, (0,0))
                ui_rects = draw_menu(screen, font_large, "TAM DUNG", menu_options, menu_selected)
            
            # Vẽ đếm ngược nếu đang trong trạng thái PLAYING và chưa hết thời gian
            if game_state == "PLAYING" and now < countdown_end_time:
                remaining = (countdown_end_time - now) // 1000 + 1
                text = str(remaining) if remaining > 0 else "GO!"
                if remaining <= 0: text = "GO!" # Just in case
                
                # Hiệu ứng chữ đếm ngược to giữa màn hình
                large_font = pygame.font.SysFont("Arial", 120, bold=True)
                shadow = large_font.render(text, True, (0, 0, 0))
                label = large_font.render(text, True, (255, 255, 0))
                lx = WIDTH // 2 - label.get_width() // 2
                ly = HEIGHT // 2 - label.get_height() // 2
                screen.blit(shadow, (lx + 4, ly + 4))
                screen.blit(label, (lx, ly))
        pygame.display.flip()
        clock.tick(FPS)
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
