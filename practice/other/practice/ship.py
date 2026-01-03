import pygame

class Ship:

    def __init__(self, ai_game):
        pygame.init()

        self.screen = ai_game.settings.screen
        self.screen_rect = self.screen.get_rect()
        
        self.ship_image = pygame.image.load("images/player1.gif")
        self.rect = self.ship_image.get_rect()
        self.rect.midbottom = self.screen_rect.midbottom

    def blitme(self):
        self.screen.blit(self.ship_image, self.rect)