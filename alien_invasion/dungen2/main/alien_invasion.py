# -*- coding: utf-8 -*-
import pygame

from settings import Settings
from ship import Ship
from check_events import CheckEvents
from update_screen import Update_screen
from update_bullet import Update_bullet
from alien import Alien


class AlienInvasion:

    def __init__(self):

        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.bg_color = self.settings.bg_color
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self.check = CheckEvents(self)
        self.update_screen = Update_screen(self)
        self.update_bullet = Update_bullet(self)

        self._create_fleet()
        pygame.display.set_caption("Alien Invasion")

    def run_game(self):

        while True:
            self.check.check_events()
            self.ship.update_ship()
            self._update_aliens()
            self.update_bullet.update()
            self.update_screen.update_screen()
            self.clock.tick(120)

    def _create_fleet(self):
        """Create the fleet of aliens."""
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        print(f"Alien size: {alien_width}x{alien_height}")

        # Calculate the number and spacing of aliens that can fit
        available_space_x = self.settings.screen_width - 2 * alien_width
        number_aliens_x = available_space_x // (2 * alien_width)
        
        available_space_y = self.settings.screen_height - (3 * alien_height) - alien_height
        number_rows = available_space_y // (2 * alien_height)
        
        print(f"Screen width: {self.settings.screen_width}, number of columns that can fit: {number_aliens_x}")
        print(f"Screen height: {self.settings.screen_height}, number of rows that can fit: {number_rows}")
        
        # Create multiple rows and columns of aliens
        for row_number in range(number_rows):
            for alien_number in range(number_aliens_x):
                self._create_alien(alien_number, row_number, alien_width, alien_height)

    def _create_alien(self, alien_number, row_number, alien_width, alien_height):
        """Create an alien and place it at the current row and column position."""
        new_alien = Alien(self)
        # Calculate the horizontal position of the alien (considering spacing)
        new_alien.x = alien_width + 2 * alien_width * alien_number
        new_alien.rect.x = new_alien.x
        # Calculate the vertical position of the alien (considering spacing)
        new_alien.rect.y = alien_height + 2 * alien_height * row_number

        self.aliens.add(new_alien)

    def _check_fleet_edges(self):

        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):

        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _update_aliens(self):
        """Update the positions of all aliens in the fleet and check for collisions."""
        self._check_fleet_edges()
        self.aliens.update()

        # Check if any aliens have hit the ship
        # if pygame.sprite.spritecollideany(self.ship, self.aliens):
            # print("Ship hit!!!")

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()