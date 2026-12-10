from circleshape import *
from constants import *
import random
import pygame
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.rotation = 0
     #self.speed = ASTEROID_SPEED

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
        if self.radius > ASTEROID_MIN_RADIUS:
            log_event("asteroid_split")
            split_angle = random.randint(20, 50)
            fragment_radius = self.radius - ASTEROID_MIN_RADIUS
            fragment1_velocity = self.velocity.rotate(split_angle) * 1.2
            fragment2_velocity = self.velocity.rotate(-split_angle) * 1.2
            fragment1 = Asteroid(self.position.x, self.position.y, fragment_radius)
            fragment2 = Asteroid(self.position.x, self.position.y, fragment_radius)
            fragment1.velocity = fragment1_velocity
            fragment2.velocity = fragment2_velocity

            self.kill()




