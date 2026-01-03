import pygame
from hocket_settings import Settings

class Hocket:
    up_flag = False
    down_flag = False
    left_flag = False
    right_flag = False
    
    def __init__(self, game):
        self.settings = Settings()

        self.screen = game.screen
        self.screen_rect = game.screen.get_rect()

        self.image = pygame.image.load("images/player1.gif")
        self.rect = self.image.get_rect()
        self.rect.midbottom = self.screen_rect.midbottom
        self.rect_y = float(self.rect.y)
        self.rect_x = float(self.rect.x)

    def update(self):

        if self.up_flag and self.rect.top > 0:
            self.rect_y -= self.settings.hocket_speeed
        if self.down_flag and self.rect.bottom < self.screen_rect.bottom:
            self.rect_y += self.settings.hocket_speeed
        if self.left_flag and self.rect.left > 0:
            self.rect_x -= self.settings.hocket_speeed
        if self.right_flag and self.rect.right < self.screen_rect.right:
            self.rect_x += self.settings.hocket_speeed

        self.rect.x = self.rect_x
        self.rect.y = self.rect_y

    def blitme(self):

        self.screen.blit(self.image, self.rect)