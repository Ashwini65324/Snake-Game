import pygame, random

pygame.init()
w, h = 400, 300
win = pygame.display.set_mode((w, h))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
block = 10
speed = 5 
x, y = w//2, h//2
dx, dy = 0, 0
snake = []
length = 1

foodx = random.randrange(0, w, 10)
foody = random.randrange(0, h, 10)

run = True
while run:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            run = False
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_LEFT:  dx, dy = -block, 0
            if e.key == pygame.K_RIGHT: dx, dy = block, 0
            if e.key == pygame.K_UP:    dx, dy = 0, -block
            if e.key == pygame.K_DOWN:  dx, dy = 0, block

    x += dx
    y += dy

    if x < 0 or x >= w or y < 0 or y >= h:
        run = False

    win.fill((0, 0, 0))
    pygame.draw.rect(win, (255, 0, 0), (foodx, foody, block, block))

    head = [x, y]
    snake.append(head)
    if len(snake) > length:
        snake.pop(0)

    for s in snake:
        pygame.draw.rect(win, (0, 255, 0), (s[0], s[1], block, block))

    if x == foodx and y == foody:
        foodx = random.randrange(0, w, 10)
        foody = random.randrange(0, h, 10)
        length += 1

    pygame.display.update()
    clock.tick(speed)   

