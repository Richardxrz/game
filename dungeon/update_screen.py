import pygame

class Update_screen:

    def __init__(self, ai_game):
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.bg_color = ai_game.bg_color
        self.ship = ai_game.ship

    def update_screen(self):
        self.screen.fill(self.bg_color)
        
        # Draw all bullets
        for bullet in self.ai_game.bullets:
            pygame.draw.rect(self.screen, bullet['color'], 
                            (bullet['x'], bullet['y'], 
                             bullet['width'], bullet['height']))
                              
        self.ship.blitme()

        pygame.display.flip()