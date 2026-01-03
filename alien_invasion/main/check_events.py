# -*- coding: utf-8 -*-
import sys
import pygame

from _fire_bullet import _fire_bullet
from button import Button
# from bullet import Bullet

class CheckEvents:
    """Class to respond to keyboard and mouse events"""

    def __init__(self, ai_game):
        """Initialize the event handler"""
        self.ai_game = ai_game
        self.ship = ai_game.ship
        self.screen = ai_game.screen
        self.fire = _fire_bullet(ai_game)
        self.button = Button(ai_game, "Play")
        self.settings = ai_game.settings
        # self.bullet = Bullet(ai_game)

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
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self.mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(event)

                # self._check_button_pos(self.mouse_pos)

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
            self.fire.add_bullets()
            # self.bullet.fire_flag = True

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
        # elif event.key == pygame.K_SPACE:
        #     self.bullet.fire_flag = False

    def _check_play_button(self, event):

        # if event.type == pygame.MOUSEBUTTONDOWN:
        if self.button.button_rect.collidepoint(self.mouse_pos) and \
        not self.ai_game.game_active:
            # Reset the game statistics.
            self.settings.initialize_dynamic_settings()
            self.ai_game.stats.reset_stats()
            self.ai_game.sb.prep_score()
            self.ai_game.sb.prep_level()
            self.ai_game.sb.prep_ship()
            self.ai_game.game_active = True

            self.ai_game.aliens.empty()
            self.ai_game.bullets.empty()

            self.ai_game._create_fleet()
            self.ai_game.ship.center_ship()

            pygame.mouse.set_visible(False)
