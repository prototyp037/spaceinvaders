import pygame

class Ship:
    def __init__(self, spaceGame):
        self.screen = spaceGame.screen
        self.screen_rect = spaceGame.screen.get_rect()
        self.image = pygame.image.load('./assets/ship.png')
        self.rect = self.image.get_rect()
        self.rect.midbottom = self.screen_rect.midbottom
        self.spaceGame = spaceGame

        self.moving_left = False
        self.moving_right = False
        self.ship_speed = spaceGame.settings.ship_speed
        self.x = float(self.rect.x)

    def update(self):
        if self.moving_left and self.rect.left>0:
            self.x-=self.ship_speed

        elif self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.ship_speed
        
        self.rect.x = self.x

    def draw(self):
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)


