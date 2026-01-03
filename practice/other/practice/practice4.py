import pygame
import sys

class Game:

    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((1280,720))
        self.screen_rect = self.screen.get_rect()
        self.ship = pygame.image.load('images/player1.gif')
        self.ship_rect = self.ship.get_rect()
        self.ship_rect.midbottom = self.screen_rect.midbottom
        self.ship_rect_x = float(self.ship_rect.x)
        self.ship_rect_y = float(self.ship_rect.y)

        pygame.display.set_caption("My Game")

    def run_game(self):
        while True:
            for event in pygame.event.get():
                if (event.type == pygame.QUIT or 
                    (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE)):
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_w or event.key == pygame.K_UP:
                        self.ship_rect.y -= 10
                    elif event.key == pygame.K_s or event.key == pygame.K_DOWN:
                        self.ship_rect.y += 10
                    elif event.key == pygame.K_a or event.key == pygame.K_LEFT:
                        self.ship_rect.x -= 10
                    elif event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                        self.ship_rect.x += 10

            self.screen.fill((204, 153, 255))
            self.screen.blit(self.ship, self.ship_rect)

            pygame.display.flip()


if __name__ == '__main__':
    game = Game()
    game.run_game()