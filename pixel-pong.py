import pygame
import sys
import random

# Initialize pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 640, 480
WHITE = (220, 220, 220)
BLACK = (20, 20, 20)
PIXEL_SIZE = 8
PADDLE_WIDTH, PADDLE_HEIGHT = PIXEL_SIZE * 2, PIXEL_SIZE * 8
BALL_SIZE = PIXEL_SIZE * 2
FPS = 60
FONT = pygame.font.Font(pygame.font.get_default_font(), 32)

# Screen setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pixel Pong")

def draw_pixel_rect(rect, color):
    # Draws a pixelated rectangle
    for x in range(rect.left, rect.right, PIXEL_SIZE):
        for y in range(rect.top, rect.bottom, PIXEL_SIZE):
            pygame.draw.rect(screen, color, (x, y, PIXEL_SIZE, PIXEL_SIZE))

def draw_text(text, pos, color=WHITE):
    img = FONT.render(text, True, color)
    screen.blit(img, pos)

def main_menu():
    while True:
        screen.fill(BLACK)
        draw_text("PIXEL PONG", (WIDTH//2 - 100, HEIGHT//2 - 80))
        draw_text("Press SPACE to Start", (WIDTH//2 - 140, HEIGHT//2))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                return

def game_over(score):
    while True:
        screen.fill(BLACK)
        draw_text("GAME OVER", (WIDTH//2 - 100, HEIGHT//2 - 80))
        draw_text(f"Score: {score}", (WIDTH//2 - 60, HEIGHT//2 - 30))
        draw_text("Press R to Restart", (WIDTH//2 - 120, HEIGHT//2 + 20))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                return

def pong_game():
    # Paddle positions
    player = pygame.Rect(PIXEL_SIZE * 2, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
    ai = pygame.Rect(WIDTH - PIXEL_SIZE * 4, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
    # Ball position and velocity
    ball = pygame.Rect(WIDTH//2 - BALL_SIZE//2, HEIGHT//2 - BALL_SIZE//2, BALL_SIZE, BALL_SIZE)
    ball_vel = [random.choice([-4, 4]), random.choice([-4, 4])]
    score = 0

    clock = pygame.time.Clock()
    running = True
    while running:
        screen.fill(BLACK)
        # Draw paddles and ball pixelated
        draw_pixel_rect(player, WHITE)
        draw_pixel_rect(ai, WHITE)
        draw_pixel_rect(ball, WHITE)
        draw_text(f"Score: {score}", (WIDTH//2 - 60, 20))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Player movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] and player.top > 0:
            player.move_ip(0, -PIXEL_SIZE * 2)
        if keys[pygame.K_DOWN] and player.bottom < HEIGHT:
            player.move_ip(0, PIXEL_SIZE * 2)

        # AI movement (simple tracking)
        if ai.centery < ball.centery and ai.bottom < HEIGHT:
            ai.move_ip(0, PIXEL_SIZE * 2)
        elif ai.centery > ball.centery and ai.top > 0:
            ai.move_ip(0, -PIXEL_SIZE * 2)

        # Ball movement
        ball.move_ip(ball_vel[0], ball_vel[1])

        # Ball collision with top/bottom
        if ball.top <= 0 or ball.bottom >= HEIGHT:
            ball_vel[1] = -ball_vel[1]

        # Ball collision with paddles
        if ball.colliderect(player):
            ball.left = player.right
            ball_vel[0] = abs(ball_vel[0])
            score += 10
        if ball.colliderect(ai):
            ball.right = ai.left
            ball_vel[0] = -abs(ball_vel[0])

        # Ball out of bounds (player loses)
        if ball.left <= 0:
            running = False

        # Ball out of bounds (AI misses, reset ball)
        if ball.right >= WIDTH:
            ball.center = (WIDTH//2, HEIGHT//2)
            ball_vel = [random.choice([-4, 4]), random.choice([-4, 4])]

        pygame.display.flip()
        clock.tick(FPS)
    return score

# Main loop
while True:
    main_menu()
    score = pong_game()
    game_over(score)