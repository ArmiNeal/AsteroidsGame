import os
import sys

os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'

import pygame

from constants import (
    SCREEN_HEIGHT, 
    SCREEN_WIDTH
)
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from circleshape import *
from shot import Shot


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
    #holds shot objects
    shots = pygame.sprite.Group()
    #creates screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    #creates containers for groups
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    #creates objects for containers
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

        #checks if player hits asteroid -- game over
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        #checks if shot hits asteroid
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    pygame.sprite.Sprite.kill(asteroid)
                    pygame.sprite.Sprite.kill(shot)


        for thing in drawable:
            thing.draw(screen)
        
        pygame.display.flip()

        dt = FPS_clock.tick(60) / 1000

        


    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")



if __name__ == "__main__":
    main()
