from pygame import *
from random import randint
import os

init()
window_size = 1200, 800
window = display.set_mode(window_size)
display.set_caption("Flappy Bird Clone")
clock = time.Clock()

# --- Налаштування гравця ---
player_rect = Rect(150, window_size[1]//2-100, 100, 100)

# ========================================================
# ЗАВАНТАЖЕННЯ КАРТИНОК (Птиця, Фон, Труби)
# ========================================================
bird_image = None
bg_image = None
pipe_image = None

# 1. Завантаження ПТИЦІ
BIRD_FILENAME = 'bird.png'
if os.path.exists(BIRD_FILENAME):
    try:
        bird_image = transform.scale(image.load(BIRD_FILENAME).convert_alpha(), (player_rect.width, player_rect.height))
        print("Успішно завантажено: Птиця")
    except Exception as e:
        print(f"Помилка завантаження птиці: {e}")

# 2. Завантаження ФОНУ
BG_FILENAME = 'background.png'
if os.path.exists(BG_FILENAME):
    try:
        bg_image = transform.scale(image.load(BG_FILENAME).convert(), window_size)
        print("Успішно завантажено: Фон")
    except Exception as e:
        print(f"Помилка завантаження фону: {e}")

# 3. Завантаження ТРУБИ
PIPE_FILENAME = 'pipe.png'
if os.path.exists(PIPE_FILENAME):
    try:
        pipe_image = image.load(PIPE_FILENAME).convert_alpha()
        print("Успішно завантажено: Труба")
    except Exception as e:
        print(f"Помилка завантаження труби: {e}")
# ========================================================

def generate_pipes(count, pipe_width=140, gap=280, min_height=50, max_height=440, distance=650):
    pipes = []
    start_x = window_size[0]
    for i in range(count):
        height = randint(min_height, max_height)
        # Для зручності додаємо тег типу труби ("top" або "bottom")
        top_pipe = {"rect": Rect(start_x, 0, pipe_width, height), "type": "top"}
        bottom_pipe = {"rect": Rect(start_x, height + gap, pipe_width, window_size[1] - (height + gap)), "type": "bottom"}
        pipes.extend([top_pipe, bottom_pipe])
        start_x += distance
    return pipes

pipes = generate_pipes(150)
main_font = font.Font(None, 100)
score = 0
lose = False

# ---------------- Головний цикл ----------------
while True:
    # Обмеження FPS до 60 кадрів/сек
    clock.tick(60)

    for e in event.get():
        if e.type == QUIT:
            quit()
            exit()

    # --- Візуалізація ФОНУ ---
    if bg_image:
        window.blit(bg_image, (0, 0))
    else:
        window.fill('sky blue')
    
    # --- Візуалізація гравця ---
    if bird_image:
        window.blit(bird_image, (player_rect.x, player_rect.y))
    else:
        draw.rect(window, 'red', player_rect)
    
    # Список для видалення труб, які вилетіли за екран
    pipes_to_remove = []

    # Перебір усіх труб
    for pipe in pipes:
        pipe_rect = pipe["rect"]

        if not lose:
            pipe_rect.x -= 5  # Рух перешкод

        # --- Візуалізація ТРУБ ---
        if pipe_image:
            # Масштабуємо картинку під поточний розмір прямокутника труби
            scaled_pipe = transform.scale(pipe_image, (pipe_rect.width, pipe_rect.height))
            
            # Якщо це верхня труба — віддзеркалюємо її по вертикалі (щоб капелюшок дивився вниз)
            if pipe["type"] == "top":
                scaled_pipe = transform.flip(scaled_pipe, False, True)
                
            window.blit(scaled_pipe, (pipe_rect.x, pipe_rect.y))
        else:
            draw.rect(window, 'green', pipe_rect)

        # Перевірка виходу труби за ліву межу
        if pipe_rect.x <= -140:
            pipes_to_remove.append(pipe)
            # Оскільки у нас дві труби (верхня і нижня), додаємо по 0.5 за кожну половину
            score += 0.5
          
        # Зіткнення з перешкодою
        if player_rect.colliderect(pipe_rect):
            lose = True

    # Безпечне видалення труб поза екраном
    for pipe in pipes_to_remove:
        if pipe in pipes:
            pipes.remove(pipe)

    # Безкінечний рівень
    if len(pipes) < 8:
        pipes.extend(generate_pipes(150))

    # Виведення рахунку чи напису Game Over
    if lose:
        game_over_text = main_font.render('GAME OVER! Press R', True, 'darkred')
        g_center = window_size[0]//2 - game_over_text.get_rect().w // 2
        window.blit(game_over_text, (g_center, window_size[1]//2 - 50))
    else:
        score_text = main_font.render(f'{int(score)}', True, 'black')
        center_text = window_size[0]//2 - score_text.get_rect().w // 2
        window.blit(score_text, (center_text, 40))

    # Керування та фізика
    keys = key.get_pressed()
    
    # Рух вгору та вниз
    if not lose:
        if keys[K_w] and player_rect.top > 0:
            player_rect.y -= 10
        if keys[K_s] and player_rect.bottom < window_size[1]:
            player_rect.y += 10

    # Перезапуск гри
    if keys[K_r] and lose:
        lose = False
        score = 0
        pipes = generate_pipes(150)
        player_rect.y = window_size[1]//2-100
from pygame import *
from random import randint
import os

init()
window_size = 1200, 800
window = display.set_mode(window_size)
display.set_caption("Flappy Bird Clone")
clock = time.Clock()

# --- Налаштування гравця ---
player_rect = Rect(150, window_size[1]//2-100, 100, 100)

# ========================================================
# ЗАВАНТАЖЕННЯ КАРТИНОК (Птиця, Фон, Труби)
# ========================================================
bird_image = None
bg_image = None
pipe_image = None
pipe_top_image = None  # Окремо для перевернутої верхньої труби

# 1. Завантаження ПТИЦІ
BIRD_FILENAME = 'bird.png'
if os.path.exists(BIRD_FILENAME):
    try:
        bird_image = transform.scale(image.load(BIRD_FILENAME).convert_alpha(), (player_rect.width, player_rect.height))
        print("Успішно завантажено: Птиця")
    except Exception as e:
        print(f"Помилка завантаження птиці: {e}")

# 2. Завантаження ФОНУ
BG_FILENAME = 'background.png'  
if os.path.exists(BG_FILENAME):
    try:
        bg_image = transform.scale(image.load(BG_FILENAME).convert(), window_size)
        print("Успішно завантажено: Фон")
    except Exception as e:
        print(f"Помилка завантаження фону: {e}")

# 3. Завантаження ТРУБИ
PIPE_FILENAME = 'pipe.png'
if os.path.exists(PIPE_FILENAME):
    try:
        pipe_image = image.load(PIPE_FILENAME).convert_alpha()
        # Створюємо перевернуту текстуру для верхньої труби
        pipe_top_image = transform.flip(pipe_image, False, True)
        print("Успішно завантажено: Труба")
    except Exception as e:
        print(f"Помилка завантаження труби: {e}")
# ========================================================

def generate_pipes(count, pipe_width=140, gap=280, min_height=50, max_height=440, distance=650):
    pipes = []
    start_x = window_size[0]
    for i in range(count):
        height = randint(min_height, max_height)
        # Додаємо мітку типу труби: 'top' або 'bottom'
        top_pipe = {"rect": Rect(start_x, 0, pipe_width, height), "type": "top"}
        bottom_pipe = {"rect": Rect(start_x, height + gap, pipe_width, window_size[1] - (height + gap)), "type": "bottom"}
        pipes.extend([top_pipe, bottom_pipe])
        start_x += distance
    return pipes

pipes = generate_pipes(150)
main_font = font.Font(None, 100)
score = 0
lose = False

# ---------------- Головний цикл ----------------
while True:
    # Обмеження кадрів до 60 FPS
    clock.tick(60)

    for e in event.get():
        if e.type == QUIT:
            quit()
            exit()

    # --- Візуалізація ФОНУ ---
    if bg_image:
        window.blit(bg_image, (0, 0))
    else:
        window.fill('sky blue')
    
    # --- Візуалізація гравця ---
    if bird_image:
        window.blit(bird_image, (player_rect.x, player_rect.y))
    else:
        draw.rect(window, 'red', player_rect)
    
    # Перебір усіх труб
    for pipe in pipes[:]:
        pipe_rect = pipe["rect"]

        if not lose:
            pipe_rect.x -= 5  # Рух перешкод

        # --- Візуалізація ТРУБ ---
        if pipe_image:
            scaled_pipe = transform.scale(
                pipe_top_image if pipe["type"] == "top" else pipe_image, 
                (pipe_rect.width, pipe_rect.height)
            )
            window.blit(scaled_pipe, (pipe_rect.x, pipe_rect.y))
        else:
            # Якщо картинок немає — малюємо колір
            color = 'dark green' if pipe["type"] == "top" else 'green'
            draw.rect(window, color, pipe_rect)

        # Перевірка виходу труби за ліву межу
        if pipe_rect.x <= -140:
            pipes.remove(pipe)
            # Оскільки видаляються дві труби окремо, кожна дає по 0.5 (разом 1.0 за пройдену пару)
            score += 0.5
          
        # Зіткнення з перешкодою
        if player_rect.colliderect(pipe_rect):
            lose = True

    # Безкінечний рівень
    if len(pipes) < 8:
        pipes.extend(generate_pipes(150))

    # Виведення рахунку або напису про програш
    if lose:
        lose_text = main_font.render('GAME OVER! Press R', True, 'red')
        lose_rect = lose_text.get_rect(center=(window_size[0]//2, window_size[1]//2))
        window.blit(lose_text, lose_rect)
    else:
        score_text = main_font.render(f'{int(score)}', True, 'black')
        center_text = window_size[0]//2 - score_text.get_rect().w // 2
        window.blit(score_text, (center_text, 40))

    # Керування та фізика
    keys = key.get_pressed()
    
    # Рух вгору та вниз
    if not lose:
        if keys[K_w] and player_rect.top > 0:
            player_rect.y -= 10
        if keys[K_s] and player_rect.bottom < window_size[1]:
            player_rect.y += 10

    # Перезапуск гри
    if keys[K_r] and lose:
        lose = False
        score = 0
        pipes = generate_pipes(150)
        player_rect.y = window_size[1]//2-100

    # --- НАЙВАЖЛИВІШЕ: Оновлення екрана ---
    display.update()
    # Оновлення екрану
    display.update()