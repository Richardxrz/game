import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):

    def __init__(self, game):

        super().__init__()
        self.game = game
        self.screen = game.screen
        self.settings = game.settings

        self.color = self.settings.bullet_color
        self.speed = self.settings.bullet_speed
        self.width = self.settings.bullet_width
        self.height = self.settings.bullet_height
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.midtop = game.hocket.rect.midtop

    def update(self):
        
        self.rect_y = float(self.rect.y)
        self.rect_y -= self.speed
        self.rect.y = self.rect_y

    def draw_bullet(self):

        pygame.draw.rect(self.screen, self.color, self.rect)