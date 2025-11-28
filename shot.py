import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS, LINE_WIDTH

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        draw_shot = pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
        return draw_shot

    def update(self, dt):
        self.position += self.velocity * dt
