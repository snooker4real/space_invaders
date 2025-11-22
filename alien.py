import pygame
from constants import *

class Alien:
    def __init__(self, x, y, row):
        self.x = x
        self.y = y
        self.width = ALIEN_WIDTH
        self.height = ALIEN_HEIGHT
        self.row = row
        self.alive = True
        
    def draw(self, screen):
        if self.alive:
            # Body
            color = RED if self.row < 2 else YELLOW if self.row < 4 else WHITE
            pygame.draw.rect(screen, color, (self.x + 5, self.y + 10, 30, 15))
            # Eyes
            pygame.draw.circle(screen, BLACK, (int(self.x + 15), int(self.y + 15)), 3)
            pygame.draw.circle(screen, BLACK, (int(self.x + 25), int(self.y + 15)), 3)
            # Antennae
            pygame.draw.line(screen, color, (self.x + 10, self.y + 10), (self.x + 8, self.y), 2)
            pygame.draw.line(screen, color, (self.x + 30, self.y + 10), (self.x + 32, self.y), 2)
            # Legs
            pygame.draw.line(screen, color, (self.x + 10, self.y + 25), (self.x + 5, self.y + 30), 2)
            pygame.draw.line(screen, color, (self.x + 20, self.y + 25), (self.x + 20, self.y + 30), 2)
            pygame.draw.line(screen, color, (self.x + 30, self.y + 25), (self.x + 35, self.y + 30), 2)
            
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)


class AlienFleet:
    def __init__(self):
        self.aliens = []
        self.direction = 1  # 1 for right, -1 for left
        self.speed = ALIEN_SPEED
        self.create_fleet()
        
    def create_fleet(self):
        start_x = 50
        start_y = 50
        spacing_x = 60
        spacing_y = 50
        
        for row in range(ALIEN_ROWS):
            for col in range(ALIEN_COLS):
                x = start_x + col * spacing_x
                y = start_y + row * spacing_y
                alien = Alien(x, y, row)
                self.aliens.append(alien)
                
    def update(self):
        # Check if fleet should change direction
        should_drop = False
        for alien in self.aliens:
            if alien.alive:
                if (alien.x <= 0 and self.direction == -1) or \
                   (alien.x >= SCREEN_WIDTH - ALIEN_WIDTH and self.direction == 1):
                    should_drop = True
                    break
                    
        if should_drop:
            self.direction *= -1
            for alien in self.aliens:
                if alien.alive:
                    alien.y += ALIEN_DROP
                    
        # Move all aliens
        for alien in self.aliens:
            if alien.alive:
                alien.x += self.speed * self.direction
                
    def draw(self, screen):
        for alien in self.aliens:
            alien.draw(screen)
            
    def get_alive_aliens(self):
        return [alien for alien in self.aliens if alien.alive]
    
    def all_destroyed(self):
        return len(self.get_alive_aliens()) == 0
    
    def reached_bottom(self):
        for alien in self.aliens:
            if alien.alive and alien.y + alien.height >= SCREEN_HEIGHT - 100:
                return True
        return False
