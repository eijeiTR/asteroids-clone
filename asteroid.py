import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        draw_asteroid = pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
        return draw_asteroid

    def update(self, dt):
        self.position += self.velocity * dt
