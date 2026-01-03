# -*- coding: utf-8 -*-
import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
    # fire_flag = False

    def __init__(self, ai_game):
        """Create a bullet object at the ship's current position."""
        super().__init__()
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        self.color = self.settings.bullet_color
        self.rect = pygame.Rect(0, 0, self.settings.bullet_width,
                                self.settings.bullet_height)

        # Set bullet position to the top of the ship
        self.rect.midtop = ai_game.ship.rect.midtop
        # Store the bullet's position as a float
        self.rect_y = float(self.rect.y)

    def update(self):
        """Move the bullet up the screen."""
        # if self.fire_flag:
        # Update the exact position of the bullet
        self.rect_y -= self.settings.bullet_speed
        # Update the rect position
        self.rect.y = self.rect_y

    def draw_bullet(self):
        """Draw the bullet to the screen."""
        pygame.draw.rect(self.screen, self.color, self.rect)