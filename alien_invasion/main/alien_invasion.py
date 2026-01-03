# -*- coding: utf-8 -*-
from time import sleep

import pygame

from settings import Settings
from game_stats import Game_Stats
from ship import Ship
from check_events import CheckEvents
from update_screen import Update_screen
from update_bullet import Update_bullet
from alien import Alien
from button import Button
from scoreboard import Scroeboard

class AlienInvasion:

    def __init__(self):
        """游戏初始化"""

        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.bg_color = self.settings.bg_color
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        self.stats = Game_Stats(self)
        self.sb = Scroeboard(self)
        self.game_active = False

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self.button = Button(self, "Play")

        self.check = CheckEvents(self)
        self.update_screen = Update_screen(self)
        self.update_bullet = Update_bullet(self)

        self._create_fleet()
        # self.button.draw_button()
        pygame.display.set_caption("Alien Invasion")

    def run_game(self):

        while True:
            self.check.check_events()

            if self.game_active:
                self.ship.update_ship()
                self._update_aliens()
                self.update_bullet.update()
                self.update_bullet._check_bullet_alien_collisions()

            self.update_screen.update_screen()
            self.clock.tick(120)
            # self.stats.keep_stats()

    def _create_fleet(self):
        """Create the fleet of aliens."""
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size

        current_x, current_y = alien_width, alien_height
        # print(alien_width, alien_height)

        while current_y < (self.screen.get_rect().height - 3 * alien_height):
            while current_x < (self.settings.screen_width - 2 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += alien_width * 2

            current_x = alien_width
            current_y += alien_height * 2

    def _create_alien(self, x_position, y_position):

        # print("x_position:", x_position, "y_position:", y_position)
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = new_alien.x
        new_alien.rect.y = y_position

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
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            # print("Ship hit!!!")
            self._ship_hit()

        self._check_aliens_bottom()

    def _ship_hit(self):
        """检查飞船碰撞"""
        if self.stats.ship_left > 0:
            self.stats.ship_left -= 1
            self.sb.prep_ship()

            self.bullets.empty()
            self.aliens.empty()

            self._create_fleet()
            self.ship.center_ship()

            sleep(0.5)
        else:
            self.game_active = False
            pygame.mouse.set_visible(True)

    def _check_aliens_bottom(self):
        """检查alien是否触底"""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.screen.get_rect().bottom:
                # Treat this the same as if the ship got hit
                self._ship_hit()
                break

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()