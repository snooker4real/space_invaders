import pygame
import sys
import random
from constants import *
from player import Player
from alien import AlienFleet
from bullet import Bullet

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Space Invaders")
        self.clock = pygame.time.Clock()
        self.font_large = pygame.font.Font(None, 74)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 28)
        
        self.state = "start"  # start, playing, game_over, victory
        self.score = 0
        self.player = None
        self.alien_fleet = None
        self.player_bullets = []
        self.alien_bullets = []
        self.last_shot_time = 0
        self.shoot_delay = 300  # milliseconds
        self.alien_shoot_timer = 0
        
    def new_game(self):
        self.player = Player(SCREEN_WIDTH // 2 - PLAYER_WIDTH // 2, SCREEN_HEIGHT - 80)
        self.alien_fleet = AlienFleet()
        self.player_bullets = []
        self.alien_bullets = []
        self.score = 0
        self.state = "playing"
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.state == "start":
                        self.new_game()
                    elif self.state == "playing":
                        self.shoot_bullet()
                    elif self.state in ["game_over", "victory"]:
                        self.state = "start"
        return True
        
    def shoot_bullet(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_shot_time > self.shoot_delay:
            bullet_x = self.player.x + self.player.width // 2 - BULLET_WIDTH // 2
            bullet_y = self.player.y
            self.player_bullets.append(Bullet(bullet_x, bullet_y, -1))
            self.last_shot_time = current_time
            
    def alien_shoot(self):
        alive_aliens = self.alien_fleet.get_alive_aliens()
        if alive_aliens and random.random() < 0.02:  # 2% chance per frame
            alien = random.choice(alive_aliens)
            bullet_x = alien.x + alien.width // 2 - BULLET_WIDTH // 2
            bullet_y = alien.y + alien.height
            self.alien_bullets.append(Bullet(bullet_x, bullet_y, 1))
            
    def update(self):
        if self.state != "playing":
            return
            
        # Handle player movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.player.move_left()
        if keys[pygame.K_RIGHT]:
            self.player.move_right()
            
        # Update alien fleet
        self.alien_fleet.update()
        
        # Update bullets
        for bullet in self.player_bullets[:]:
            bullet.update()
            if not bullet.active:
                self.player_bullets.remove(bullet)
                
        for bullet in self.alien_bullets[:]:
            bullet.update()
            if not bullet.active:
                self.alien_bullets.remove(bullet)
                
        # Alien shooting
        self.alien_shoot()
        
        # Check collisions
        self.check_collisions()
        
        # Check win/lose conditions
        if self.alien_fleet.all_destroyed():
            self.state = "victory"
        elif self.alien_fleet.reached_bottom():
            self.state = "game_over"
            
    def check_collisions(self):
        # Player bullets hitting aliens
        for bullet in self.player_bullets[:]:
            if not bullet.active:
                continue
            bullet_rect = bullet.get_rect()
            for alien in self.alien_fleet.aliens:
                if alien.alive and bullet_rect.colliderect(alien.get_rect()):
                    alien.alive = False
                    bullet.active = False
                    self.score += 10
                    if bullet in self.player_bullets:
                        self.player_bullets.remove(bullet)
                    break
                    
        # Alien bullets hitting player
        player_rect = self.player.get_rect()
        for bullet in self.alien_bullets[:]:
            if bullet.active and bullet.get_rect().colliderect(player_rect):
                self.state = "game_over"
                
    def draw(self):
        self.screen.fill(BLACK)
        
        if self.state == "start":
            self.draw_start_screen()
        elif self.state == "playing":
            self.draw_game()
        elif self.state == "game_over":
            self.draw_game_over_screen()
        elif self.state == "victory":
            self.draw_victory_screen()
            
        pygame.display.flip()
        
    def draw_start_screen(self):
        title = self.font_large.render("SPACE INVADERS", True, GREEN)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(title, title_rect)
        
        instructions = self.font_medium.render("Press SPACE to Start", True, WHITE)
        inst_rect = instructions.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(instructions, inst_rect)
        
        controls = self.font_small.render("LEFT/RIGHT arrows to move, SPACE to shoot", True, CYAN)
        ctrl_rect = controls.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
        self.screen.blit(controls, ctrl_rect)
        
    def draw_game(self):
        self.player.draw(self.screen)
        self.alien_fleet.draw(self.screen)
        
        for bullet in self.player_bullets:
            bullet.draw(self.screen)
        for bullet in self.alien_bullets:
            bullet.draw(self.screen)
            
        # Draw score
        score_text = self.font_small.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        
    def draw_game_over_screen(self):
        game_over = self.font_large.render("GAME OVER", True, RED)
        go_rect = game_over.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(game_over, go_rect)
        
        score = self.font_medium.render(f"Final Score: {self.score}", True, WHITE)
        score_rect = score.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(score, score_rect)
        
        restart = self.font_small.render("Press SPACE to return to menu", True, CYAN)
        restart_rect = restart.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
        self.screen.blit(restart, restart_rect)
        
    def draw_victory_screen(self):
        victory = self.font_large.render("VICTORY!", True, GREEN)
        vic_rect = victory.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(victory, vic_rect)
        
        score = self.font_medium.render(f"Final Score: {self.score}", True, WHITE)
        score_rect = score.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(score, score_rect)
        
        restart = self.font_small.render("Press SPACE to return to menu", True, CYAN)
        restart_rect = restart.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
        self.screen.blit(restart, restart_rect)
        
    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
            
        pygame.quit()
        sys.exit()
