



class Settings:
    def __init__(self):
        self.screen_width = 640
        self.screen_height = 480
        self.bgColor = "black"

        self.ship_speed = 3

        self.bullet_speed = 30
        self.bullet_width = 4
        self.bullet_height = 15
        self.bullet_color = (10,200,233)
        self.bullets_allowed = 3
        
        self.alien_speed = 1
        self.fleet_direction = 1  # 1 represents right; -1 represents left
        self.alien_drop_speed = 50

        self.ship_limit = 3


