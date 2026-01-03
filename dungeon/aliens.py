import pygame

class Alien:

    def __init__(self, ai_game):
        
        self.ai_game = ai_game

        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings

        self.image = pygame.image.load("images/alien1.png")
        self.rect = self.image.get_rect()
        self.x = self.rect.x
        self.y = self.rect.y

    def blitme(self):
        self.screen.blit(self.image, self.rect)

    # def update(self)