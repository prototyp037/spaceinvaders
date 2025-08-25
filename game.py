#game.py


import pygame
import sys


#this code is gonna be the game skeleton


class SpaceInvaderGame:
    def __init__(self):
        
        pygame.init()
        self.clock = pygame.time.Clock()
        self.screen = pygame.display.set_mode((640,480))


    def run_game(self):
        while True:
            self.check_events()
            self.update_objects()
            self.update_screen()
            self.clock.tick(60)

    
    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
        
    def update_objects(self):
        pass

    def update_screen(self):
        pass






if __name__ == "__main__":

    game = SpaceInvaderGame()
    game.run_game()

    