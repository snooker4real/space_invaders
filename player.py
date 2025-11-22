import pygame
from constants import *

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = PLAYER_WIDTH
        self.height = PLAYER_HEIGHT
        self.speed = PLAYER_SPEED
        self.lives = 3
        
    def move_left(self):
        self.x -= self.speed
        if self.x < 0:
            self.x = 0
            
    def move_right(self):
        self.x += self.speed
        if self.x > SCREEN_WIDTH - self.width:
            self.x = SCREEN_WIDTH - self.width
            
    def draw(self, screen):
        # Draw player ship
        # Base
        pygame.draw.rect(screen, GREEN, (self.x, self.y + 20, self.width, 20))
        # Cockpit
        pygame.draw.polygon(screen, CYAN, [
            (self.x + self.width // 2 - 10, self.y + 20),
            (self.x + self.width // 2 + 10, self.y + 20),
            (self.x + self.width // 2, self.y)
        ])
        # Wings
        pygame.draw.polygon(screen, GREEN, [
            (self.x, self.y + 40),
            (self.x, self.y + 20),
            (self.x + 15, self.y + 30)
        ])
        pygame.draw.polygon(screen, GREEN, [
            (self.x + self.width, self.y + 40),
            (self.x + self.width, self.y + 20),
            (self.x + self.width - 15, self.y + 30)
        ])
        
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
