import pygame
from settings import *

class Tile(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, color=GREY):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
