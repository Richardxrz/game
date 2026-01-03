import pygame
from alien import Alien

class Update_screen:

    def __init__(self, ai_game):
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.bg_color = ai_game.bg_color
        self.ship = ai_game.ship
        self.aliens = ai_game.aliens
        self.alien = Alien(ai_game)

    def update_screen(self):
        self.screen.fill(self.bg_color)
        for bullet in self.ai_game.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()
        self.aliens.draw(self.screen)
        # self.alien.blitme()
        """
        The reason for using draw instead of blitme here is that
        if I want to generate multiple alien objects,
        I need to use a group
        But using blit requires adding a loop and is very inefficient
        It's better to use a group directly
        as groups have built-in methods
        to achieve the corresponding functionality， which is draw.
        """
        pygame.display.flip()