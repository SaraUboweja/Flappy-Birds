import pygame
import random
import time
pygame.init()
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()
FPS = 60
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
BLUE = (135, 206, 235)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 60)
bird_radius = 15
gravity = 0.5
jump_strength = -8
pipe_width = 60
pipe_gap = 150
pipe_speed = 3
def create_pipe():
    height = random.randint(100, 400)
    top = pygame.Rect(WIDTH, 0, pipe_width, height)
    bottom = pygame.Rect(WIDTH, height + pipe_gap, pipe_width, HEIGHT)
    return top, bottom
def draw_score(score):
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))
def draw_text_center(text, font, color, y):
    rendered = font.render(text, True, color)
    rect = rendered.get_rect(center=(WIDTH//2, y))
    screen.blit(rendered, rect)
def countdown():
    for i in range(3, 0, -1):
        screen.fill(BLUE)
        draw_text_center(str(i), big_font, WHITE, HEIGHT // 2)
        pygame.display.update()
        pygame.time.delay(1000)
def game_loop():
    bird_x = 80
    bird_y = HEIGHT // 2
    bird_velocity = 0
    pipes = [create_pipe()]
    score = 0
    running = True
    game_over_flag = False
    while running:
        clock.tick(FPS)
        screen.fill(BLUE)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not game_over_flag:
                    bird_velocity = jump_strength
            if event.type == pygame.MOUSEBUTTONDOWN and game_over_flag:
                if restart_button.collidepoint(event.pos):
                    return True
        if not game_over_flag:
            bird_velocity += gravity
            bird_y += bird_velocity
            bird_rect = pygame.Rect(
                bird_x - bird_radius,
                bird_y - bird_radius,
                bird_radius * 2,
                bird_radius * 2
            )
            pygame.draw.circle(screen, WHITE, (bird_x, int(bird_y)), bird_radius)
            for pipe in pipes:
                pipe[0].x -= pipe_speed
                pipe[1].x -= pipe_speed
                pygame.draw.rect(screen, GREEN, pipe[0])
                pygame.draw.rect(screen, GREEN, pipe[1])
                if bird_rect.colliderect(pipe[0]) or bird_rect.colliderect(pipe[1]):
                    game_over_flag = True
            if pipes[-1][0].x < WIDTH - 200:
                pipes.append(create_pipe())
                score += 1
            if pipes[0][0].x < -pipe_width:
                pipes.pop(0)
            if bird_y > HEIGHT or bird_y < 0:
                game_over_flag = True
            draw_score(score)
        else:
            draw_text_center("Game Over", big_font, RED, HEIGHT//2 - 50)
            restart_button = pygame.Rect(WIDTH//2 - 70, HEIGHT//2 + 10, 140, 50)
            pygame.draw.rect(screen, GREEN, restart_button)
            draw_text_center("Restart", font, WHITE, HEIGHT//2 + 35)
        pygame.display.update()
running_program = True
while running_program:
    countdown()
    running_program = game_loop()
pygame.quit()