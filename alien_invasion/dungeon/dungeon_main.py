# -*- coding: utf-8 -*-
import pygame
from settings import Settings
from ship import Ship
from check_events import CheckEvents
from update_screen import Update_screen

class AlienInvasion:

    def __init__(self):

        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.bg_color = self.settings.bg_color
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        self.ship = Ship(self)
        self.bullets = []
        self.check = CheckEvents(self)
        self.update_screen = Update_screen(self)
        
        pygame.display.set_caption("Alien Invasion")
    
        self.last_bullet_time = 0

    def run_game(self):

        while True:
            self.check.check_events()
            self.ship.update_ship()
            
            current_time = pygame.time.get_ticks()
            if self.check.space_pressed:

                if current_time - self.last_bullet_time > self.settings.bullet_fire_interval:
                    self.check._fire_bullet()
                    self.last_bullet_time = current_time
            
            self.update_bullets()
            self.update_screen.update_screen()
            self.clock.tick(120)
    
    def update_bullets(self):
        """Update bullet positions and remove bullets that have disappeared"""
        # Create a new list to store bullets that are still on the screen
        active_bullets = []
        
        # Update the position of each bullet
        for bullet in self.bullets:
            # Move the bullet
            bullet['y'] -= self.settings.bullet_speed
            
            # Check if the bullet is still on the screen
            if bullet['y'] > 0:
                active_bullets.append(bullet)
        
        # Keep only the bullets that are still on the screen
        self.bullets = active_bullets

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()