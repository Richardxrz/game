import pygame
import sys
from settings import Settings
from ship import Ship

class Game:

    def __init__(self):
        pygame.init()

        self.settings = Settings()
        self.clock = pygame.time.Clock()
        self.ship = Ship(self)

    def running(self):
        """游戏主逻辑"""
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        sys.exit()

            self.settings.screen.fill(self.settings.bg_color)

            self.ship.blitme()
            pygame.display.flip()
            self.clock.tick(60)

if __name__ == "__main__":
    ai = Game()
    ai.running()