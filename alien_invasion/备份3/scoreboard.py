import pygame.font
from pygame.sprite import Sprite, Group

from ship import Ship

class Scoreboard:

    def __init__(self, ai_game):
        """Class to report scoring information."""
        #set initial msg
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats
        #set text
        self.text_color = (30,30,30)
        self.font = pygame.font.SysFont(None, 48)
        #Prepare the initial score images
        self.prep_score()
        self.prep_hight_score()
        self.prep_level()
        self.prep_ship()

    def prep_score(self):
        """Turn the score into a rendered image."""
        rounded_score = round(self.stats.score, -1)
        score_str = f'{rounded_score:,}'
        self.score_image = self.font.render(score_str, True,
                        self.text_color, self.settings.bg_color)
        #Display the score at the top right of the screen
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    def prep_hight_score(self):
        """Turn the high score into a rendered image."""
        self.high_score = round(self.stats.high_score, -1)
        high_score_str = f'{self.high_score:,}'
        self.high_score_image = self.font.render(high_score_str, True,
                            self.text_color, self.settings.bg_color)
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.midtop = self.screen_rect.midtop
        self.high_score_rect.y = 20
    
    def prep_level(self):
        """Turn the level into a rendered image."""
        level_str = f'level:{str(self.stats.level)}'
        self.level_image = self.font.render(level_str, True,
                            self.text_color, self.settings.bg_color)
        self.level_image_rect = self.level_image.get_rect()
        self.level_image_rect.top = 20
        self.level_image_rect.left = 20

    def prep_ship(self):
        """Show how many ships are left."""
        self.ships = Group()
        for ship_number in range(self.stats.ship_left):
            ship = Ship(self.ai_game)
            ship.rect.x = 20 + ship_number * ship.rect.width
            ship.rect.y = self.level_image_rect.bottom + 5
            self.ships.add(ship)

    def check_high_score(self):
        """Check to see if there's a new high score."""
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            #If a new high score is achieved, update it
            self.prep_hight_score()

    def show_score(self):
        """Draw scores, level, and ships to the screen."""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_image_rect)
        self.ships.draw(self.screen)