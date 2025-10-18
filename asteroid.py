from circleshape import *
from constants import ASTEROID_MIN_RADIUS
import random



class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)

    
    def draw(self, screen):
            pygame.draw.circle(screen, "white", self.position, self.radius, 2)
        
    def update(self, dt):
            self.position += (self.velocity * dt)

    def split(self):
        self.random_angle = random.uniform(20,50)
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
            return
        else:
            self.new_radius = self.radius - ASTEROID_MIN_RADIUS

            self.kill()
            
            vel_a = self.velocity.rotate(self.random_angle) * 1.2
            new_a = Asteroid(self.position.x, self.position.y, self.new_radius)
            new_a.velocity = vel_a
            
            vel_b = self.velocity.rotate(-self.random_angle) * 1.2
            new_b = Asteroid(self.position.x, self.position.y, self.new_radius)
            new_b.velocity = vel_b




