import pygame

class Game:

    def __init__(self):
        
        self.screen = pygame.display.set_mode((1280, 720))
        self.bg_color = (153,153,255)
        self.clock = pygame.time.Clock()