import pygame

class Player:

    def __init__(self, game):
        
        self.game = game
        self.screen = game.screen
        self.screen_rect = game.screen.get_rect()

        self.image = pygame.image.load('img/player.png')
        self.rect = self.image.get_rect()
        self.rect.midleft = self.screen_rect.midleft
        self.rect_y = float(self.rect.y)

    def update(self):

        self.rect_y += self.game.settings.player_speed
        self.rect.y = self.rect_y

    def blitme(self):
        self.screen.blit(self.image, self.rect)