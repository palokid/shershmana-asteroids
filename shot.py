from circleshape import CircleShape
from constants import LINE_WIDTH
import pygame

class Shot(CircleShape):


    def draw(self, screen):
        pygame.draw.circle(screen, 'white', (self.position), self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt




