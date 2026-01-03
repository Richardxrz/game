import pygame

class Update_bullet:

    def __init__(self, ai_game):
        self.ai_game = ai_game
    
    def update(self):
        
        self.ai_game.bullets.update()

        for bullet in self.ai_game.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.ai_game.bullets.remove(bullet)
            # print(len(self.ai_game.bullets))

    def _check_bullet_alien_collisions(self):
        """Check for bullet-alien collisions"""
        collisions = pygame.sprite.groupcollide(
            self.ai_game.bullets, self.ai_game.aliens, True, True)

        if not self.ai_game.aliens:
            # Check if aliens group is empty
            self.ai_game.bullets.empty()
            self.ai_game._create_fleet()
            self.ai_game.settings.increase_speed()

            # Increase level
            self.ai_game.stats.level += 1
            self.ai_game.sb.prep_level()

        if collisions:
            # Check for collisions
            for aliens in collisions.values():
                self.ai_game.stats.score += self.ai_game.settings.alien_points * len(aliens)
            # self.ai_game.stats.score += self.ai_game.settings.alien_points
            self.ai_game.sb.prep_score()
            self.ai_game.sb.check_high_score()