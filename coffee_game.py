import pygame
import random
import sys
import os

pygame.init()

# ---------------- WINDOW ----------------
WIDTH, HEIGHT = 950, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("☕ Cozy Coffee Shop Deluxe ☕")
clock = pygame.time.Clock()

# ---------------- COLORS ----------------
CREAM = (245, 234, 211)
COFFEE_BROWN = (111, 78, 55)
LATTE = (198, 134, 66)
SOFT_GREEN = (167, 201, 87)
SOFT_RED = (217, 120, 120)
TEXT = (60, 40, 30)
WHITE = (255, 255, 255)

# ---------------- FONTS ----------------
font = pygame.font.SysFont("comicsansms", 26)
big_font = pygame.font.SysFont("comicsansms", 60)
emoji_font = pygame.font.SysFont("Segoe UI Emoji", 100)

# ---------------- RECIPES ----------------
recipes = {
    "Espresso": ["Coffee"],
    "Latte": ["Coffee", "Milk"],
    "Cappuccino": ["Coffee", "Milk", "Sugar"],
    "Mocha": ["Coffee", "Milk", "Sugar"],
    "Iced Coffee": ["Coffee", "Ice"]
}

orders = list(recipes.keys())
customers = ["👩", "👨", "🧑", "👵", "👴"]

# ---------------- BEST SCORE ----------------
if os.path.exists("best_score.txt"):
    with open("best_score.txt", "r") as f:
        best_score = int(f.read())
else:
    best_score = 0

# ---------------- GAME VARIABLES ----------------
game_state = "menu"
countdown = 3
current_order = random.choice(orders)
current_customer = random.choice(customers)
selected_ingredients = []
score = 0
level = 1
time_left = 60
happiness = 100

animations = []

pygame.time.set_timer(pygame.USEREVENT, 1000)

# ---------------- FUNCTIONS ----------------

def save_best_score():
    with open("best_score.txt", "w") as f:
        f.write(str(best_score))

def draw_text(text, x, y, color=TEXT, big=False):
    img = big_font.render(text, True, color) if big else font.render(text, True, color)
    screen.blit(img, (x, y))

def draw_speech_bubble(text, x, y):
    rect = pygame.Rect(x, y, 260, 90)
    pygame.draw.rect(screen, WHITE, rect, border_radius=15)
    pygame.draw.rect(screen, COFFEE_BROWN, rect, 3, border_radius=15)
    draw_text(text, x + 15, y + 30)

def draw_happiness_bar(value, x, y):
    pygame.draw.rect(screen, SOFT_RED, (x, y, 200, 20), border_radius=10)
    pygame.draw.rect(screen, SOFT_GREEN, (x, y, 2 * value, 20), border_radius=10)
    draw_text("Happiness", x, y - 25)

def draw_animations():
    for anim in animations[:]:
        anim["y"] -= 1.5
        anim["alpha"] -= 6

        surf = font.render(anim["text"], True, COFFEE_BROWN)
        surf.set_alpha(anim["alpha"])
        screen.blit(surf, (anim["x"], anim["y"]))

        if anim["alpha"] <= 0:
            animations.remove(anim)

def new_order():
    global current_customer
    current_customer = random.choice(customers)
    return random.choice(orders)

def check_order():
    global score, best_score, current_order, selected_ingredients
    global happiness, level

    if sorted(selected_ingredients) == sorted(recipes[current_order]):
        score += 20
        happiness = min(100, happiness + 10)
    else:
        score = max(0, score - 10)
        happiness -= 15

    level = score // 100 + 1

    if score > best_score:
        best_score = score
        save_best_score()

    selected_ingredients = []
    current_order = new_order()

def reset_game():
    global score, level, time_left, happiness, selected_ingredients, game_state
    score = 0
    level = 1
    time_left = 60
    happiness = 100
    selected_ingredients = []
    game_state = "menu"

def draw_menu():
    screen.fill(CREAM)

    title_font = pygame.font.SysFont("Segoe UI Emoji", 60)
    title = title_font.render("☕ Cozy Coffee Shop Deluxe ☕", True, COFFEE_BROWN)
    screen.blit(title, title.get_rect(center=(WIDTH//2, 120)))

    draw_text("Recipes:", 120, 220)
    draw_text("Latte - Milk, Coffee", 120, 260)
    draw_text("Cappuccino - Milk, Coffee, Sugar", 120, 300)
    draw_text("Espresso - Coffee", 120, 340)
    draw_text("Mocha - Milk, Coffee, Sugar", 120, 380)
    draw_text("Iced Coffee - Coffee, Ice", 120, 420)

    pygame.draw.rect(screen, LATTE, (350, 470, 250, 80), border_radius=12)
    draw_text("Start Game", 420, 490)

# ---------------- MAIN LOOP ----------------

running = True

while running:
    screen.fill(CREAM)

    if game_state == "menu":
        draw_menu()

    elif game_state == "countdown":
        draw_text("Get Ready!", 350, 200, COFFEE_BROWN, True)
        draw_text(str(countdown), 450, 300, SOFT_RED, True)

    elif game_state == "playing":

        screen.blit(emoji_font.render(current_customer, True, COFFEE_BROWN), (700, 250))
        draw_speech_bubble(f"I want {current_order}", 580, 150)

        draw_text(f"Score: {score}", 60, 40)
        draw_text(f"Best Score: {best_score}", 60, 75)
        draw_text(f"Time: {int(time_left)}", 60, 110)
        draw_text(f"Level: {level}", 60, 145)
        draw_text("Selected:", 60, 180)
        draw_text(", ".join(selected_ingredients), 60, 215)

        draw_text("1-Coffee  2-Milk  3-Sugar  4-Ice  ENTER-Serve", 60, 520)

        draw_happiness_bar(happiness, 580, 450)
        draw_animations()

        if happiness <= 0:
            game_state = "gameover"

    elif game_state == "gameover":
        draw_text("GAME OVER", 330, 180, SOFT_RED, True)
        draw_text(f"Final Score: {score}", 360, 260)
        draw_text(f"Best Score: {best_score}", 360, 300)
        draw_text("Click to Restart", 350, 360)

    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if game_state == "menu":
            if event.type == pygame.MOUSEBUTTONDOWN:
                game_state = "countdown"
                pygame.time.set_timer(pygame.USEREVENT + 1, 1000)

        elif game_state == "countdown":
            if event.type == pygame.USEREVENT + 1:
                countdown -= 1
                if countdown < 0:
                    game_state = "playing"
                    pygame.time.set_timer(pygame.USEREVENT + 1, 0)
                    countdown = 3

        elif game_state == "playing":

            if event.type == pygame.KEYDOWN:

                if event.key in (pygame.K_1, pygame.K_KP1):
                    selected_ingredients.append("Coffee")
                    animations.append({"text": "+Coffee", "x": 200, "y": 250, "alpha": 255})

                elif event.key in (pygame.K_2, pygame.K_KP2):
                    selected_ingredients.append("Milk")
                    animations.append({"text": "+Milk", "x": 200, "y": 250, "alpha": 255})

                elif event.key in (pygame.K_3, pygame.K_KP3):
                    selected_ingredients.append("Sugar")
                    animations.append({"text": "+Sugar", "x": 200, "y": 250, "alpha": 255})

                elif event.key in (pygame.K_4, pygame.K_KP4):
                    selected_ingredients.append("Ice")
                    animations.append({"text": "+Ice", "x": 200, "y": 250, "alpha": 255})

                elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    check_order()

            if event.type == pygame.USEREVENT:
                time_left -= 1
                if time_left <= 0:
                    game_state = "gameover"

        elif game_state == "gameover":
            if event.type == pygame.MOUSEBUTTONDOWN:
                reset_game()

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()