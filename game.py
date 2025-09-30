import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Brick Breaker")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BRICK_COLOR = (200, 0, 0)
PADDLE_COLOR = (0, 0, 200)
BALL_COLOR = (0, 200, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Paddle
PADDLE_WIDTH = 100
PADDLE_HEIGHT = 10
paddle = pygame.Rect(WIDTH // 2 - PADDLE_WIDTH // 2, HEIGHT - 40, PADDLE_WIDTH, PADDLE_HEIGHT)
paddle_speed = 7

# Ball
BALL_RADIUS = 8
ball = pygame.Rect(WIDTH // 2, HEIGHT // 2, BALL_RADIUS * 2, BALL_RADIUS * 2)
ball_speed_x = 5 * random.choice((1, -1))
ball_speed_y = -5

# Bricks
BRICK_ROWS = 5
BRICK_COLS = 10
BRICK_WIDTH = WIDTH // BRICK_COLS
BRICK_HEIGHT = 30
bricks = []

def create_bricks():
    for row in range(BRICK_ROWS):
        for col in range(BRICK_COLS):
            brick = pygame.Rect(col * BRICK_WIDTH + 5, row * BRICK_HEIGHT + 5, BRICK_WIDTH - 10, BRICK_HEIGHT - 10)
            bricks.append(brick)

create_bricks()

# Font
font = pygame.font.SysFont(None, 36)

def draw_text(text, x, y, color=WHITE):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

# Game loop
running = True
game_over = False
score = 0

while running:
    clock.tick(FPS)

    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    if not game_over:
        # Move paddle
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and paddle.left > 0:
            paddle.x -= paddle_speed
        if keys[pygame.K_RIGHT] and paddle.right < WIDTH:
            paddle.x += paddle_speed

        # Move ball
        ball.x += ball_speed_x
        ball.y += ball_speed_y

        # Wall collision
        if ball.left <= 0 or ball.right >= WIDTH:
            ball_speed_x *= -1
        if ball.top <= 0:
            ball_speed_y *= -1

        # Paddle collision
        if ball.colliderect(paddle):
            ball_speed_y *= -1
            ball.y = paddle.top - BALL_RADIUS * 2

        # Brick collision
        hit_index = ball.collidelist(bricks)
        if hit_index != -1:
            hit_brick = bricks.pop(hit_index)
            ball_speed_y *= -1
            score += 10

        # Bottom of screen
        if ball.bottom >= HEIGHT:
            game_over = True

        # Draw objects
        pygame.draw.rect(screen, PADDLE_COLOR, paddle)
        pygame.draw.ellipse(screen, BALL_COLOR, ball)

        for brick in bricks:
            pygame.draw.rect(screen, BRICK_COLOR, brick)

        draw_text(f"Score: {score}", 10, 10)

        # Win condition
        if not bricks:
            draw_text("YOU WIN!", WIDTH // 2 - 80, HEIGHT // 2, BALL_COLOR)
            game_over = True
    else:
        draw_text("GAME OVER! Press R to Restart or Q to Quit", WIDTH // 2 - 220, HEIGHT // 2, RED := (255, 0, 0))
        keys = pygame.key.get_pressed()
        if keys[pygame.K_r]:
            # Reset game
            paddle.x = WIDTH // 2 - PADDLE_WIDTH // 2
            ball.x, ball.y = WIDTH // 2, HEIGHT // 2
            ball_speed_x = 5 * random.choice((1, -1))
            ball_speed_y = -5
            bricks.clear()
            create_bricks()
            score = 0
            game_over = False
        elif keys[pygame.K_q]:
            pygame.quit()
            sys.exit()

    pygame.display.flip()
