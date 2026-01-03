class GameStats:

    def __init__(self, ai_game):
        """Initialize game statistics."""
        self.settings = ai_game.settings
        self.reset_stats()
        self.high_score = 0
        
    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ship_left = self.settings.ship_limit
        self.score = 0
        self.level = 1

    # Future feature: Auto-save high score record (persistent storage, not changed after game exit)