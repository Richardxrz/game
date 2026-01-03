import pygame

class Settings:

    def __init__(self):
        self.screen = pygame.display.set_mode((1280,720))
        self.bg_color = (204,153,255)
        self.ship_speed = 1.5
        pygame.display.set_caption("Alien invasion")