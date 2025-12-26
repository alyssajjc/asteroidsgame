from circleshape import CircleShape
from constants import *
from shot import Shot
import pygame

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0,1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        move_vector = pygame.Vector2(0, 1)
        move_vector = move_vector.rotate(self.rotation)
        move_vector = move_vector * PLAYER_SPEED * dt
        self.position += move_vector

    def update(self, dt):
        self.shot_cooldown -= dt
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(dt)
        if keys[pygame.K_d]:
            self.rotate(dt * -1)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(dt * -1)
        if keys[pygame.K_SPACE]:
            self.shoot()


    def shoot(self):
        if self.shot_cooldown <= 0:
            shot = Shot(self.position[0], self.position[1])
            shot_velocity = pygame.Vector2(0,1)
            shot_velocity = shot_velocity.rotate(self.rotation)
            shot_velocity = shot_velocity * PLAYER_SHOOT_SPEED
            shot.velocity = shot_velocity
            self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

