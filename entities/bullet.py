import pygame
from settings import *

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, direction):
        super().__init__()
        # Membuat peluru berwarna kuning kotak ukuran 10x10
        self.image = pygame.Surface((10, 10))
        self.image.fill(YELLOW)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        
        # Direction didapat dari normalisasi vektor Player Aiming
        self.direction = direction
        self.pos = pygame.math.Vector2(self.rect.center)
        self.speed = BULLET_SPEED

    def update(self, dt):
        # Gerakkan peluru berdasarkan vektor laju
        self.pos += self.direction * self.speed * dt
        self.rect.center = (round(self.pos.x), round(self.pos.y))
        
        # Lenyapkan proyektor object dari memory ketika melesat lewat di ujung kamera
        if (self.rect.right < -50 or self.rect.left > SCREEN_WIDTH + 50 or
            self.rect.bottom < -50 or self.rect.top > SCREEN_HEIGHT + 50):
            self.kill()
