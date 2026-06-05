import os

os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'

import pygame

from constants import (
    SCREEN_HEIGHT, 
    SCREEN_WIDTH
    )
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField


def main():
    pygame.init()

    FPS_clock = pygame.time.Clock()
    dt = 0.0
    #holds all objects that can be updated THESE ARE LIKE LISTS
    updatable = pygame.sprite.Group()
    #holds all objects that can be drawn THESE ARE LIKE LISTS
    drawable = pygame.sprite.Group()
    #holds all asteroids
    asteroids = pygame.sprite.Group()
    #creates screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)

    #creates objects
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()


    #creates infinite loop to display a black screen
    while True:
        log_state()

        #creates ability to exit from game
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        #creates screen background color
        screen.fill("black")
        
        updatable.update(dt)

        for thing in drawable:
            thing.draw(screen)
        
        pygame.display.flip()

        dt = FPS_clock.tick(60) / 1000

        


    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")



if __name__ == "__main__":
    main()
