import pygame
from pygame import font

class Button:

    def __init__(self, ai_game, msg):

        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        #set button
        self.width, self.height = 200, 50
        self.button_color = (0,135,0)
        self.text_color = (255,255,255)
        #set font, button position
        self.font = font.SysFont(None, 48)
        self.button_rect = pygame.Rect(0,0,self.width,self.height)
        self.button_rect.center = self.screen_rect.center

        self._prep_msg(msg)

    def _prep_msg(self, msg):

        self.msg_image = self.font.render(msg, True, self.text_color,
                                            self.button_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.button_rect.center

    def draw_button(self):

        self.screen.fill(self.button_color, self.button_rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)