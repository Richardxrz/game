# -*- coding: utf-8 -*-
from bullet import Bullet

class _fire_bullet:

    def __init__(self, ai_game):
        """Initialize the bullet firing system"""
        self.ai_game = ai_game

    def add_bullets(self):
        """Create a new bullet and add it to the bullets group"""
        if self.ai_game.settings.bullets_allowed > len(self.ai_game.bullets):
            new_bullet = Bullet(self.ai_game)
            self.ai_game.bullets.add(new_bullet)