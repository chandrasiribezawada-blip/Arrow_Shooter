import pygame
import random
import math

# Initialize Pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Archery Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

BLUE = (0, 0, 255)
YELLOW = (255, 215, 0)
BROWN = (139, 69, 19)
DARK_BROWN = (100, 50, 20)
GRAY = (200, 200, 200)

# Clock
clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont(None, 36)

# Target setup
target_radius = 30
target_x = random.randint(100, WIDTH - 100)
target_y = random.randint(100, HEIGHT - 200)

# Arrow setup
arrow_pos = [WIDTH // 2, HEIGHT - 50]
arrow_speed = 10
arrow_angle = 0
arrow_fired = False

# Score
score = 0

def draw_target(x, y):
    pygame.draw.circle(screen, RED, (x, y), target_radius)
    pygame.draw.circle(screen, BLUE, (x, y), target_radius - 10)
    pygame.draw.circle(screen, YELLOW, (x, y), target_radius - 20)

def draw_arrow(pos, angle):
    end_x = pos[0] + 50 * math.cos(math.radians(angle))
    end_y = pos[1] - 50 * math.sin(math.radians(angle))
    pygame.draw.line(screen, DARK_BROWN, pos, (end_x, end_y), 5)
    pygame.draw.polygon(screen, BLACK, [(end_x, end_y),
                                        (end_x - 5, end_y + 10),
                                        (end_x + 5, end_y + 10)])

def draw_score():
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

# Game over flag
game_over = False

running = True
while running:
    screen.fill(WHITE)
    pygame.draw.line(screen, GRAY, (0, HEIGHT - 40), (WIDTH, HEIGHT - 40), 3)  # Ground line

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and not game_over:
            if event.key == pygame.K_SPACE and not arrow_fired:
                arrow_fired = True
                angle = arrow_angle
                arrow_dx = arrow_speed * math.cos(math.radians(angle))
                arrow_dy = -arrow_speed * math.sin(math.radians(angle))

    if not game_over:
        # Arrow movement
        if arrow_fired:
            arrow_pos[0] += arrow_dx
            arrow_pos[1] += arrow_dy

        # Draw target and arrow
        draw_target(target_x, target_y)
        draw_arrow(arrow_pos, arrow_angle)
        draw_score()

        # Check for hit
        if arrow_fired:
            dist = math.hypot(arrow_pos[0] - target_x, arrow_pos[1] - target_y)
            if dist < target_radius:
                score += 1
                arrow_fired = False
                arrow_pos = [WIDTH // 2, HEIGHT - 50]
                target_x = random.randint(100, WIDTH - 100)
                target_y = random.randint(100, HEIGHT - 200)
            elif (arrow_pos[0] > WIDTH or arrow_pos[0] < 0 or
                  arrow_pos[1] > HEIGHT or arrow_pos[1] < 0):
                # Missed the target → End game
                game_over = True

        # Control arrow angle
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            arrow_angle += 1
        if keys[pygame.K_RIGHT]:
            arrow_angle -= 1
    else:
        # Display final score
        game_over_text = font.render("Game Over!", True, BLACK)
        final_score_text = font.render(f"Final Score: {score}", True, BLACK)
        screen.blit(game_over_text, (WIDTH // 2 - 80, HEIGHT // 2 - 30))
        screen.blit(final_score_text, (WIDTH // 2 - 100, HEIGHT // 2 + 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()