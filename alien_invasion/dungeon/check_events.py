# -*- coding: utf-8 -*-
import pygame
import sys

class CheckEvents:
    """Class to respond to keyboard and mouse events"""
    
    def __init__(self, ai_game):
        """Initialize the event handler"""
        self.ai_game = ai_game
        self.ship = ai_game.ship
        self.screen = ai_game.screen
        self.space_pressed = False
    
    def check_events(self):
        """Respond to keypresses and mouse events"""
        for event in pygame.event.get():
            if (event.type == pygame.QUIT or 
                (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE)):
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
    
    def _check_keydown_events(self, event):
        """Respond to key presses"""
        if event.key == pygame.K_w or event.key == pygame.K_UP:
            self.ship.up_flag = True
        elif event.key == pygame.K_s or event.key == pygame.K_DOWN:
            self.ship.down_flag = True
        elif event.key == pygame.K_a or event.key == pygame.K_LEFT:
            self.ship.left_flag = True
        elif event.key == pygame.K_d or event.key == pygame.K_RIGHT:
            self.ship.right_flag = True
        elif event.key == pygame.K_SPACE:
            self.space_pressed = True
    
    def _check_keyup_events(self, event):
        """Respond to key releases"""
        if event.key == pygame.K_w or event.key == pygame.K_UP:
            self.ship.up_flag = False
        elif event.key == pygame.K_s or event.key == pygame.K_DOWN:
            self.ship.down_flag = False
        elif event.key == pygame.K_a or event.key == pygame.K_LEFT:
            self.ship.left_flag = False
        elif event.key == pygame.K_d or event.key == pygame.K_RIGHT:
            self.ship.right_flag = False
        elif event.key == pygame.K_SPACE:
            self.space_pressed = False
    
    def _fire_bullet(self):
        """Create a new bullet and add it to the bullets list"""
        # Create a new bullet from the top of the ship
        bullet = {
            'x': self.ship.rect.midtop[0] - self.ai_game.settings.bullet_width // 2,
            'y': self.ship.rect.midtop[1],
            'width': self.ai_game.settings.bullet_width,
            'height': self.ai_game.settings.bullet_height,
            'color': self.ai_game.settings.bullet_color
        }
        self.ai_game.bullets.append(bullet)
        # elif event.key == pygame.K_SPACE:
        #     self.bullet.fire_flag = False