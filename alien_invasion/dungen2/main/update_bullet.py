import pygame

class Update_bullet:

    def __init__(self, ai_game):
        self.ai_game = ai_game
    
    def update(self):
        
        self.ai_game.bullets.update()

        for bullet in self.ai_game.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.ai_game.bullets.remove(bullet)
            print(len(self.ai_game.bullets))

        collisions = pygame.sprite.groupcollide(
            self.ai_game.bullets, self.ai_game.aliens, True, True)