import pygame
import random

from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius, 
            LINE_WIDTH
            )

    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)

    def split(self) -> None:
        self.kill()
        #if small asteroid we're done
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        #else we need to split, and determine size and trajectory
        else:
            log_event("asteroid_split")
            rand_angle = random.uniform(20, 50)
            first_new_asteroid_vector = self.velocity.rotate(rand_angle)
            second_new_asteroid_vector = self.velocity.rotate(-rand_angle)
            self.radius -= ASTEROID_MIN_RADIUS
            first_split_asteroid = Asteroid(self.position.x, self.position.y, self.radius)
            second_split_asteroid = Asteroid(self.position.x, self.position.y, self.radius)
            first_split_asteroid.velocity = first_new_asteroid_vector * 1.2
            second_split_asteroid.velocity = second_new_asteroid_vector * 1.2

