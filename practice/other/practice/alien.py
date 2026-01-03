import pygame

class Alien:
    
    def __init__(self, ai_game):
        self.screen = ai_game.settings.screen
        self.screen_rect = pygame