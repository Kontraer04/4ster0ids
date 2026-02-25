import pygame
import constants
import circleshape
import logger
import random


class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,constants.LINE_WIDTH)

    def update(self,dt):
        self.position += (self.velocity*dt)

    def split(self):
        pygame.sprite.Sprite.kill(self)
        if self.radius<=constants.ASTEROID_MIN_RADIUS:
            return
        else:
            logger.log_event("asteroid_split")
            New_Radius = self.radius - constants.ASTEROID_MIN_RADIUS
            New_Angle = (random.uniform(20, 50))

            New_Vector_1 = self.velocity.rotate(New_Angle)
            New_Vector_2 = self.velocity.rotate(-New_Angle)

            Asteroid_1 = Asteroid(self.position.x, self.position.y, New_Radius)
            Asteroid_1.velocity = New_Vector_1*1.2 #1.2 because faster moving childs
            Asteroid_2 = Asteroid(self.position.x, self.position.y, New_Radius)
            Asteroid_2.velocity = New_Vector_2*1.2 #1.2 because faster moving childs
            