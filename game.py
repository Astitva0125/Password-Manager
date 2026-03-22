import pygame
import random
import sys

pygame.init()

# Window
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Milkglass Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BROWN = (150, 75, 0)
ALMOND_COLOR = (210, 180, 140)
RED = (200, 0, 0)
BLUE = (173, 216, 230)
GREY = (50, 50, 50)

# Fonts
title_font = pygame.font.SysFont("Arial", 48, bold=True)
font = pygame.font.SysFont("Arial", 32, bold=True)

# Object settings
FALL_SPEED = 4
ITEM_SIZE = 30

# Game variables
score = 0
mode = None  # Will be set from menu
items = []

clock = pygame.time.Clock()

def draw_milk_glass():
    """Draw a stylized glass of milk at the bottom."""
    glass_width = 120
    glass_height = 150
    x = WIDTH // 2 - glass_width // 2
    y = HEIGHT - glass_height - 20

    # Glass outline
    pygame.draw.rect(screen, GREY, (x, y, glass_width, glass_height), 4, border_radius=10)
    # Milk fill
    pygame.draw.rect(screen, WHITE, (x + 4, y + 4, glass_width - 8, glass_height - 8), border_radius=8)

def spawn_item():
    """Spawn a random item based on mode."""
    if mode == "low":
......        item_type = random.choices(["peanut", "almond", "bomb"], weights=[2, 2, 6])[0]
    else:
        item_type = random.choices(["peanut", "almond", "bomb"], weights=[5, 5, 2])[0]
    x = random.randint(0, WIDTH - ITEM_SIZE)
    items.append({"type": item_type, "x": x, "y": 0})

def draw_items():
    for item in items:
        if item["type"] == "peanut":
            pygame.draw.circle(screen, BROWN, (item["x"], item["y"]), ITEM_SIZE // 2)
        elif item["type"] == "almond":
            pygame.draw.ellipse(screen, ALMOND_COLOR, (item["x"], item["y"], ITEM_SIZE, ITEM_SIZE))
        elif item["type"] == "bomb":
            pygame.draw.circle(screen, BLACK, (item["x"], item["y"]), ITEM_SIZE // 2)
            pygame.draw.line(screen, RED, (item["x"] - 8, item["y"] - 8), (item["x"] + 8, item["y"] + 8), 3)
            pygame.draw.line(screen, RED, (item["x"] - 8, item["y"] + 8), (item["x"] + 8, item["y"] - 8), 3)

def game_over():
    over_text = font.render(f"Game Over! Final Score: {score}", True, RED)
    screen.blit(over_text, (WIDTH // 2 - 200, HEIGHT // 2))
    pygame.display.flip()
    pygame.time.wait(2500)
    pygame.quit()
    sys.exit()

def start_menu():
    """Display start menu and let player pick mode."""
    global mode
    while True:
        screen.fill(BLUE)
        title = title_font.render("Milkglass Game", True, BLACK)
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 100))

        # Draw buttons
        high_btn = pygame.Rect(WIDTH // 2 - 100, 250, 200, 60)
        low_btn = pygame.Rect(WIDTH // 2 - 100, 350, 200, 60)

        pygame.draw.rect(screen, WHITE, high_btn, border_radius=10)
        pygame.draw.rect(screen, WHITE, low_btn, border_radius=10)

        high_text = font.render("High Calorie", True, BLACK)
        low_text = font.render("Low Calorie", True, BLACK)
        screen.blit(high_text, (WIDTH // 2 - high_text.get_width() // 2, 265))
        screen.blit(low_text, (WIDTH // 2 - low_text.get_width() // 2, 365))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if high_btn.collidepoint(event.pos):
                    mode = "high"
                    return
                elif low_btn.collidepoint(event.pos):
                    mode = "low"
                    return

        pygame.display.flip()
        clock.tick(60)

# --- Start the menu before game ---
start_menu()

# Main game loop
while True:
    screen.fill(BLUE)
    draw_milk_glass()

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            for item in items[:]:
                item_rect = pygame.Rect(item["x"], item["y"], ITEM_SIZE, ITEM_SIZE)
                if item_rect.collidepoint(mx, my):
                    if event.button == 3:  # Right click
                        if item["type"] == "peanut":
                            score += 10
                            items.remove(item)
                        else:
                            game_over()
                    elif event.button == 1:  # Left click
                        if item["type"] == "bomb":
                            score += 5
                            items.remove(item)
                        else:
                            game_over()

    # Spawn items randomly
    if random.randint(1, 30) == 1:
        spawn_item()

    # Move items
    for item in items:
        item["y"] += FALL_SPEED
        if item["y"] > HEIGHT - 150:  # Milk glass zone
            if item["type"] == "bomb" and mode == "high":
                game_over()
            elif item["type"] in ["peanut", "almond"] and mode == "low":
                game_over()
            items.remove(item)

    # Draw items
    draw_items()

    # Draw score
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    # Draw mode
    mode_text = font.render(f"Mode: {mode}", True, BLACK)
    screen.blit(mode_text, (WIDTH - 180, 10))

    pygame.display.flip()
    clock.tick(60)
