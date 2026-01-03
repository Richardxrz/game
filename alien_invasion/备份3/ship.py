import pygame
from pygame.sprite import Sprite

class Ship(Sprite):
    up_flag = False
    down_flag = False
    left_flag = False
    right_flag = False

    def __init__(self, ai_game):
        """Initialize the ship and set its starting position."""
        super().__init__()
        self.settings = ai_game.settings

        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        self.image = pygame.image.load(
            'images/player1.gif')
        self.rect = self.image.get_rect()
        self.rect.midbottom = self.screen_rect.midbottom
        self.rect_x = float(self.rect.x)
        self.rect_y = float(self.rect.y)
        
        


    def blitme(self):
        self.screen.blit(self.image, self.rect)

    def update_ship(self):
        """Update the ship's position based on the movement flags."""
        # Move the ship up
        if self.up_flag and self.rect.top > 0:
            self.rect_y -= self.settings.ship_speed
            self.rect.y = self.rect_y
        # Move the ship down
        if self.down_flag and self.rect.bottom < self.screen.get_rect().bottom:
            self.rect_y += self.settings.ship_speed
            self.rect.y = self.rect_y
        # Move the ship left
        if self.left_flag and self.rect.left > 0:
            self.rect_x -= self.settings.ship_speed
            self.rect.x = self.rect_x
        # Move the ship right
        if self.right_flag and self.rect.right < self.screen.get_rect().right:
            self.rect_x += self.settings.ship_speed
            self.rect.x = self.rect_x

    def center_ship(self):
        """Center the ship on the screen."""
        self.rect.midbottom = self.screen_rect.midbottom
        self.rect_x = float(self.rect.x)
        self.rect_y = float(self.rect.y)