import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    
    def __init__(self, game):
        super().__init__()  # Correct parent constructor call
        self.screen = game.screen
        self.image = pygame.image.load('./assets/alien.bmp')
        self.rect = self.image.get_rect()
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        self.x = float(self.rect.x)
        self.settings = game.settings

    def update(self):
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x

    def check_edges(self):
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)
    
    

    