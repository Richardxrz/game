import pygame
from pygame.sprite import Sprite

class Alien(Sprite):

    def __init__(self, ai_game):
        super().__init__()
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.speed = self.settings.alien_speed

        # Load image using absolute path to avoid Unicode encoding issues
        self.image = pygame.image.load('e:/code/python/game/images/alien1.png')
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

    def check_edges(self):

        screen_rect = self.ai_game.screen.get_rect()
        if self.rect.right >= screen_rect.right or self.rect.left <= 0:
            return True
        #or:
        #return (self.recct.right >= screen_rect.right) or (self.left <= 0)

    def update(self):

        self.x += self.speed * self.settings.fleet_direction
        self.rect.x = self.x

    # def blitme(self):

    #     self.screen.blit(self.image, self.rect)