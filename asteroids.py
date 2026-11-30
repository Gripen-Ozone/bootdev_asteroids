from circleshape import *
from constants import *

class asteroid(CircleShape):
    __init__(self, x, y, radius):
    super().__init__(x, y, radius)
    self.radius = ASTEROID_RADIUS
    self.rotation = 0
    self.speed = ASTEROID_SPEED

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(screen, "white", self.circle(), LINE_WIDTH)
    
    def move(self, velocity, )