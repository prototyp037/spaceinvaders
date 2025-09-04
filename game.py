#game.py


import pygame
import sys


from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien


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

        self.aliens = pygame.sprite.Group()
        self._create_fleet()


        pygame.display.set_caption("Space Invaders")

        


    def run_game(self):
        #this is the main loop. The loop will exit properly because the check_events function can kill the program
        while True:

            #this checks all keyboard events
            self._check_events()

            # Update bullets and check for collisions
            self.update_bullets()

            #update ship
            self.ship.update()

            self._check_fleet_edges()
            self.aliens.update()

            #draws everything on screen
            self.update_screen()
            self.clock.tick(60)


    #update the screen with the ship and background color
    def update_screen(self):
        self.screen.fill(self.settings.bgColor)
        self.ship.draw()
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        # Draw all aliens
        for alien in self.aliens.sprites():
            self.screen.blit(alien.image, alien.rect)
        
        pygame.display.flip()

    def fire_bullet(self):
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    #this is the main check event loops (I think it pygame would have a list of events for each tick)
    def _check_events(self):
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

    #creates a fleet of aliens

    def _create_fleet(self):
        alien = Alien(self)
        self.aliens.add(alien)
        alien_width = alien.rect.width
        current_x = alien_width
        while (current_x < (self.settings.screen_width)):
            newAlien = Alien(self)
            newAlien.x = current_x
            newAlien.rect.x = current_x
            self.aliens.add(newAlien)
            current_x += alien_width * 2

    def _check_fleet_edges(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet()
                break
    
    def _change_fleet(self):
        # Move all aliens down and change direction
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.alien_drop_speed
        # Reverse the direction once for the entire fleet
        self.settings.fleet_direction *= -1

    def update_bullets(self):

        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

        collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)

        if not self.aliens:
            self.bullets.empty()
            self._create_fleet()



if __name__ == "__main__":

    game = SpaceInvaderGame()
    game.run_game()

