import pygame
from constants import *

class Bullet:
    def __init__(self, x, y, direction):
        self.x = x
        self.y = y
        self.width = BULLET_WIDTH
        self.height = BULLET_HEIGHT
        self.speed = BULLET_SPEED if direction == -1 else ALIEN_BULLET_SPEED
        self.direction = direction  # -1 for up (player), 1 for down (alien)
        self.active = True
        
    def update(self):
        self.y += self.speed * self.direction
        if self.y < 0 or self.y > SCREEN_HEIGHT:
            self.active = False
            
    def draw(self, screen):
        if self.active:
            color = CYAN if self.direction == -1 else RED
            pygame.draw.rect(screen, color, (self.x, self.y, self.width, self.height))
            
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
