import pygame
from alien import Alien
from button import Button

class Update_screen:

    def __init__(self, ai_game):
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.bg_color = ai_game.bg_color
        self.ship = ai_game.ship
        self.aliens = ai_game.aliens
        self.alien = Alien(ai_game)
        self.button = Button(ai_game, "Play")
        self.sb = ai_game.sb

    def update_screen(self):
        self.screen.fill(self.bg_color)
        for bullet in self.ai_game.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()
        self.aliens.draw(self.screen)
        self.sb.show_score()

        if not self.ai_game.game_active:
            self.button.draw_button()

        pygame.display.flip()