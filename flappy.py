import pygame
import random

pygame.init()

# Screen
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
BLUE = (0, 150, 255)
BLACK = (0, 0, 0)

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

# Bird
bird_x = 50
bird_y = HEIGHT // 2
bird_radius = 15
bird_velocity = 0
gravity = 0.5
jump_strength = -8

# Pipes
pipe_width = 60
pipe_gap = 150
pipe_speed = 3
pipes = []

def create_pipe():
    height = random.randint(100, 400)
    top = pygame.Rect(WIDTH, 0, pipe_width, height)
    bottom = pygame.Rect(WIDTH, height + pipe_gap, pipe_width, HEIGHT)
    return top, bottom

pipes.append(create_pipe())

score = 0
game_over = False

running = True
while running:
    clock.tick(60)
    screen.fill(BLUE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                bird_velocity = jump_strength
            if event.key == pygame.K_r and game_over:
                bird_y = HEIGHT // 2
                bird_velocity = 0
                pipes.clear()
                pipes.append(create_pipe())
                score = 0
                game_over = False

    if not game_over:
        # Bird physics
        bird_velocity += gravity
        bird_y += bird_velocity

        # Move pipes
        for pipe in pipes:
            pipe[0].x -= pipe_speed
            pipe[1].x -= pipe_speed

        # Remove old pipes
        if pipes[0][0].x < -pipe_width:
            pipes.pop(0)
            pipes.append(create_pipe())
            score += 1

        # Collision
        bird_rect = pygame.Rect(bird_x - bird_radius, bird_y - bird_radius,
                                bird_radius * 2, bird_radius * 2)
        for pipe in pipes:
            if bird_rect.colliderect(pipe[0]) or bird_rect.colliderect(pipe[1]):
                game_over = True

        if bird_y > HEIGHT or bird_y < 0:
            game_over = True

    # Draw bird
    pygame.draw.circle(screen, WHITE, (bird_x, int(bird_y)), bird_radius)

    # Draw pipes
    for pipe in pipes:
        pygame.draw.rect(screen, GREEN, pipe[0])
        pygame.draw.rect(screen, GREEN, pipe[1])

    # Score
    score_text = font.render(str(score), True, WHITE)
    screen.blit(score_text, (WIDTH // 2, 20))

    if game_over:
        text = font.render("Game Over! Press R", True, WHITE)
        screen.blit(text, (60, HEIGHT // 2))

    pygame.display.update()

pygame.quit()