import pygame
import sys

class Game:
    def __init__(self):
        """初始化游戏参数"""
        pygame.init()

        self.screen = pygame.display.set_mode((1280, 780))
        self.bg_color = (230, 230, 230)
        self.running = True
        self.ship_x = 640
        self.ship_y = 390
        pygame.display.set_caption("Alien invasion")

        self.screen.fill(self.bg_color)

    def run_game(self):
        """游戏主循环"""
        while self.running:
            for event in pygame.event.get():
                if event.type in pygame.pygame.QUIT:
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        sys.exit()
                    if event.key == pygame.K_w:
                        self.ship_y -= 1
                    if event.key == pygame.K_s:
                        self.ship_y += 1