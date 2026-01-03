import sys
import pygame

screen = pygame.display.set_mode((1280,720))
bg_clolor = (153,204,255)
clock = pygame.time.Clock()

pygame.display.set_caption("Test1")

while True:
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            print(event.key)
        if event.type == pygame.QUIT:
            sys.exit()
        elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    sys.exit()

    screen.fill(bg_clolor)
    pygame.display.flip()
    clock.tick(60)