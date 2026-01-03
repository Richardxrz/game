class Game_Stats:

    def __init__(self, ai_game):
        
        self.settings = ai_game.settings
        self.reset_stats()
        self.high_score = 0
        # self.prep_high_score()

    def reset_stats(self):

        self.ship_left = self.settings.ship_limit
        self.score = 0
        self.level = 1

    #以下是新功能等待开发：每次游戏自动保存得分记录（永久保存，游戏退出后不改变）
    # def keep_stats(self):

    #     self.high_score_record = self.high_score