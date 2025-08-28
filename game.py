#game.py


import pygame
import sys


from settings import Settings
from ship import Ship
from bullet import Bullet


#this code is gonna be the game skeleton


class SpaceInvaderGame:

    def __init__(self):
        
        #initialize variables and objects for the game
        pygame.init()
        self.clock = pygame.time.Clock()
        self.screen = pygame.display.set_mode((640,480))
        
        self.settings = Settings()
        self.ship = Ship(self)

        self.bullets = pygame.sprite.Group()


        pygame.display.set_caption("Space Invaders")

        


    def run_game(self):
        #this is the main loop. The loop will exit properly because the check_events function can kill the program
        while True:

            #this checks all keyboard events
            self.check_events()

            #this updates bullets (gets rid of old bullets too)
            self.bullets.update()
            for bullet in self.bullets.copy():
                if bullet.rect.bottom <= 0:
                    self.bullets.remove(bullet)

            #update ship
            self.ship.update()
            #draws everything on screen
            self.update_screen()
            self.clock.tick(60)


    #update the screen with the ship and background color
    def update_screen(self):
        self.screen.fill(self.settings.bgColor)
        self.ship.draw()
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        pygame.display.flip()

    def fire_bullet(self):
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    #this is the main check event loops (I think it pygame would have a list of events for each tick)
    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    self.ship.moving_right = True
                elif event.key == pygame.K_LEFT:
                    self.ship.moving_left = True
                elif event.key == pygame.K_SPACE:
                    self.fire_bullet()

            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_RIGHT:
                    self.ship.moving_right = False
                elif event.key == pygame.K_LEFT:
                    self.ship.moving_left = False





if __name__ == "__main__":

    game = SpaceInvaderGame()
    game.run_game()

