class Settings:

    def __init__(self):
        """Initialize the game's settings"""
        #set screen
        self.screen_width = 1200
        self.screen_height = 710
        self.bg_color = (204, 153, 255)
        #set ship
        self.ship_speed = 1.5
        self.ship_limit = 2
        #set bullet
        self.bullet_speed = 2.5
        self.bullet_width = 200
        self.bullet_height = 15
        self.bullets_allowed = 3
        self.bullet_color = (255, 255, 0)
        #set alien
        self.alien_speed = 1.0
        self.fleet_drop_speed = 30.0
        self.fleet_direction = 1
        #set game speed up scale
        self.speedup_scale = 1.5
        self.score_scale = 1.5

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Initialize settings that change throughout the game"""
        self.ship_speed = 1.5
        self.bullet_speed = 2.5
        self.alien_speed = 1.0
        #fleet_direction of 1 represents right; -1 represents left
        self.fleet_direction = 1
        self.alien_points = 50


    def increase_speed(self):

        self.ship_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale

        self.alien_points = int(self.alien_points * self.score_scale)
