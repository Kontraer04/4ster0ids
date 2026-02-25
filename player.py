import pygame
import constants
import shot
from circleshape import*


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, radius=constants.PLAYER_RADIUS)
        self.rotation=0
        self.rot_speed=constants.PLAYER_TURN_SPEED
        self.speed=constants.PLAYER_SPEED
        self.shoot_cooldown= constants.PLAYER_SHOOT_COOLDOWN_SECONDS 

    def draw(self, screen):
        pygame.draw.polygon(screen,"white",self.triangle(),constants.LINE_WIDTH)       

    def triangle(self):
        #def triangle provided by assignment
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def rotate(self, dt):
        #modify rotational posistion of player
        self.rotation += self.rot_speed*dt
    
    def move(self,dt):
        unit_vector =pygame.Vector2(0,1)
    # a unit vector pointing straight down from (0, 0) to (0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
    # Rotate vector by player´s rotation to poit at same direction as player
    # .rotate() returns a new vector — it doesn't modify the original.
    # That's why it assigns the result to rotated_vector.
        rotated_with_speed_vector = rotated_vector * self.speed * dt
    # Multiply the vector by PLAYER_SPEED * dt so that the vector
    # is the length the player should move during this frame.
        self.position += rotated_with_speed_vector
    # Add the vector to the player's position to move them.


    def update(self, dt):
        #input via controll for rotation of player
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
        
        self.shoot_cooldown -= dt


    def shoot(self):
        if self.shoot_cooldown>0:
            pass
        else:
            self.shoot_cooldown = constants.PLAYER_SHOOT_COOLDOWN_SECONDS

            New_Bullet = shot.Shot(self.position.x, self.position.y)
            orientation = pygame.Vector2(0,1)
            orientation = orientation.rotate(self.rotation)
            New_Bullet.velocity= orientation *(constants.PLAYER_SHOT_SPEED)

    