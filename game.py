import pygame
import random

pygame.init()

# Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch & Shoot")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

clock = pygame.time.Clock()

# Player
player_width = 50
player_height = 20
player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - 50
player_speed = 10

# Ball
ball_radius = 10
ball_x = random.randint(ball_radius, WIDTH - ball_radius)
ball_y = 0
ball_speed = 5

# Bullets
bullets = []
bullet_width = 5
bullet_height = 10
bullet_speed = 10

# Score
score = 0
font = pygame.font.SysFont(None, 36)

running = True
while running:
    clock.tick(60)
    screen.fill(WHITE)

    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # 🔫 LEFT MOUSE CLICK → FIRE BULLET
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left click
                bullet_x = player_x + player_width // 2
                bullet_y = player_y
                bullets.append(pygame.Rect(bullet_x, bullet_y, bullet_width, bullet_height))

    # PLAYER MOVEMENT
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_d] and player_x < WIDTH - player_width:
        player_x += player_speed

    # BALL MOVEMENT
    ball_y += ball_speed
    if ball_y > HEIGHT:
        ball_y = 0
        ball_x = random.randint(ball_radius, WIDTH - ball_radius)

    # BULLET MOVEMENT
    for bullet in bullets[:]:
        bullet.y -= bullet_speed
        if bullet.y < 0:
            bullets.remove(bullet)

        # BULLET HIT BALL
        if bullet.colliderect(
            pygame.Rect(ball_x - ball_radius, ball_y - ball_radius,
                        ball_radius * 2, ball_radius * 2)
        ):
            bullets.remove(bullet)
            score += 1
            ball_y = 0
            ball_x = random.randint(ball_radius, WIDTH - ball_radius)

    # DRAW PLAYER
    pygame.draw.rect(screen, BLUE, (player_x, player_y, player_width, player_height))

    # DRAW BALL
    pygame.draw.circle(screen, RED, (ball_x, ball_y), ball_radius)

    # DRAW BULLETS
    for bullet in bullets:
        pygame.draw.rect(screen, BLACK, bullet)

    # SCORE
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    pygame.display.update()

pygame.quit()
