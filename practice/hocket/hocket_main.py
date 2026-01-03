import sys
import pygame
# from hocket_bullet import Bullet
from hocket import Hocket
from hocket_settings import Settings

class Game:

    def __init__(self):
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width,self.settings.screen_height))
        self.bg_color = self.settings.bg_color
        self.clock = pygame.time.Clock()
        self.hocket = Hocket(self)
        # self.bullet = Bullet(self)
        # self.bullets = pygame.sprite.Group()

        pygame.display.set_caption("Game")

    def check(self):

        for event in pygame.event.get():
            if (event.type == pygame.QUIT or
                event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if (event.key == pygame.K_UP or event.key == pygame.K_w):
                    self.hocket.up_flag = True
                elif (event.key == pygame.K_DOWN or event.key == pygame.K_s):
                    self.hocket.down_flag = True
                elif (event.key == pygame.K_LEFT or event.key == pygame.K_a):
                    self.hocket.left_flag = True
                elif (event.key == pygame.K_RIGHT or event.key == pygame.K_d):
                    self.hocket.right_flag = True
                # elif (event.key == pygame.K_SPACE):
                #     for bullet in self.bullets.sprites():
                #         if bullet.rect.bottom <= 0:
                #             self.bullets.remove(bullet)

            elif event.type == pygame.KEYUP:
                if (event.key == pygame.K_w or event.key == pygame.K_UP):
                    self.hocket.up_flag = False
                elif (event.key == pygame.K_s or event.key == pygame.K_DOWN):
                    self.hocket.down_flag = False
                elif (event.key == pygame.K_a or event.key == pygame.K_LEFT):
                    self.hocket.left_flag = False
                elif (event.key == pygame.K_d or event.key == pygame.K_RIGHT):
                    self.hocket.right_flag = False

    def run(self):

        while True:
            self.check()
            self.hocket.update()
            self.bullet.update()
            self.update_screen()
            self.clock.tick(120)

    def update_screen(self):

        self.screen.fill(self.bg_color)
        self.hocket.blitme()
        self.bullet.draw_bullet()

        pygame.display.flip()

if __name__ == '__main__':
    ai = Game()
    ai.run()