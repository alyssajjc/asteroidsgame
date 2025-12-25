import pygame

class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y , radius):
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass

    def collides_with(self, other):
        distance = pow(pow((self.position[0] - other.position[0]), 2) + pow((self.position[1] - other.position[1]), 2), 0.5)
        if distance <= self.radius + other.radius:
            return True
        return False