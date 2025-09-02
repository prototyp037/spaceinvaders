import pygame
import math
class Bullet(pygame.sprite.Sprite):

    def __init__(self, spaceGame):
        super().__init__()
        self.screen = spaceGame.screen
        self.settings = spaceGame.settings

        self.rect = pygame.Rect(0,0,self.settings.bullet_width, self.settings.bullet_height)
        self.rect.midtop = spaceGame.ship.rect.midtop

        self.y = float(self.rect.y)

        self.color = self.settings.bullet_color
        self.speed = self.settings.bullet_speed

    def update(self):
        self.y -= self.speed
        self.rect.y = self.y

    def draw_bullet(self):
        pygame.draw.rect(self.screen, self.color, self.rect)