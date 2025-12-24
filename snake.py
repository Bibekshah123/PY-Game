import pygame
import random

pygame.init()

# Window size
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Clock
clock = pygame.time.Clock()
snake_block = 20
snake_speed = 10

# Font
font = pygame.font.SysFont(None, 35)

def draw_snake(snake_list):
    for block in snake_list:
        pygame.draw.rect(screen, GREEN, block)

def show_score(score):
    text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(text, (10, 10))

def game_over():
    text = font.render("Game Over! Press R to Restart", True, RED)
    screen.blit(text, (100, HEIGHT // 2))
    pygame.display.update()

def game_loop():
    x = WIDTH // 2
    y = HEIGHT // 2
    dx = 0
    dy = 0

    snake_list = []
    snake_length = 1

    food_x = random.randrange(0, WIDTH, snake_block)
    food_y = random.randrange(0, HEIGHT, snake_block)

    score = 0
    running = True
    game_close = False

    while running:

        while game_close:
            screen.fill(WHITE)
            game_over()
            show_score(score)

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        game_loop()
                    if event.key == pygame.K_q:
                        running = False
                        game_close = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    dx = -snake_block
                    dy = 0
                elif event.key == pygame.K_RIGHT:
                    dx = snake_block
                    dy = 0
                elif event.key == pygame.K_UP:
                    dy = -snake_block
                    dx = 0
                elif event.key == pygame.K_DOWN:
                    dy = snake_block
                    dx = 0

        # Move snake
        x += dx
        y += dy

        # Wall collision
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            game_close = True

        screen.fill(WHITE)
        pygame.draw.rect(screen, RED, (food_x, food_y, snake_block, snake_block))
        snake_head = pygame.Rect(x, y, snake_block, snake_block)
        snake_list.append(snake_head)

        if len(snake_list) > snake_length:
            del snake_list[0]

        # Self collision
        for block in snake_list[:-1]:
            if block.colliderect(snake_head):
                game_close = True

        draw_snake(snake_list)
        show_score(score)

        pygame.display.update()

        # Food collision
        if snake_head.colliderect(pygame.Rect(food_x, food_y, snake_block, snake_block)):
            food_x = random.randrange(0, WIDTH, snake_block)
            food_y = random.randrange(0, HEIGHT, snake_block)
            snake_length += 1
            score += 1

        clock.tick(snake_speed)

    pygame.quit()

game_loop()
