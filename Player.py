import pygame
import os
from Settings import LEBAR, TINGGI, gravity
from Character import Character

class Player(Character):
    def __init__(self, x, y, lebar, tinggi):
        super().__init__(x, y, lebar, tinggi)
        self.image = pygame.image.load("./assets/images/IDLE.png")
        self.image = pygame.transform.scale(self.image, (lebar, tinggi))    
        self.speed = 4
        self.vel_y = 0
        self.jump_pow = -8
        self.gravity = gravity
        self.on_ground = False
        self.jump_count = 0
        #idle animasi
        self.idle_images = [
            pygame.transform.scale(pygame.image.load("./assets/images/IDLE.png"), (lebar, tinggi)),
            pygame.transform.scale(pygame.image.load("./assets/images/IDLE_2.png"), (lebar, tinggi)),
            pygame.transform.scale(pygame.image.load("./assets/images/IDLE_3.png"), (lebar, tinggi)),
            pygame.transform.scale(pygame.image.load("./assets/images/IDLE_4.png"), (lebar, tinggi))
        ]
        self.run_images = [
            pygame.transform.scale(pygame.image.load("./assets/images/RUN.png"), (lebar, tinggi)),
            pygame.transform.scale(pygame.image.load("./assets/images/RUN_2.png"), (lebar, tinggi)),
        ]
        self.attack_images = [
            # pygame.transform.scale(pygame.image.load("./assets/images/ATTACK.png"), (lebar, tinggi)),
            pygame.transform.scale(pygame.image.load("./assets/images/ATTACK 2.png"), (lebar, tinggi)),
            pygame.transform.scale(pygame.image.load("./assets/images/ATTACK 3.png"), (lebar, tinggi)),
        ]
        self.dash_images = [
            pygame.transform.scale(pygame.image.load("./assets/images/Dash.png"), (lebar, tinggi)),
        ]
        self.hitbox = pygame.Rect(self.x, self.y, self.lebar, self.tinggi)
        self.attacking = False
        self.moving = False
        self.frame_index = 0
        self.animasi_speed = 0.1
        self.anim = self.idle_images[self.frame_index]
        self.max_hp = 10
        self.hp = 10
        self.hit_cooldown = 0
        # Fitur Dash
        self.dash_speed = 10
        self.dashing = False
        self.dash_duration = 0
        self.dash_cooldown = 0
        self.direction = 1
        self.attack_cd = 40 
        self.hit = False
        self.rect = pygame.Rect(self.x, self.y + 40, self.lebar, self.tinggi - 60)
        self.body = pygame.Rect(self.x, self.y, self.lebar, self.tinggi)
        

    def move(self, keys):
        self.moving = False
        # 1. Logika Dash
        if self.dash_duration > 0:
            self.x += self.dash_speed * self.direction
            self.dash_duration -= 1
            self.vel_y = 0 
            self.dashing = True
            self.attacking = False
        else:
            self.dashing = False
            if keys[pygame.K_a]:
                self.x -= self.speed
                self.direction = -1
                self.moving = True

            elif keys[pygame.K_d]:
                self.x += self.speed
                self.direction = 1
                self.moving = True

        if self.hp < 0:
            self.hp = 0
        #attack
        if keys[pygame.K_j] and not self.attacking:
            self.attacking = True
            self.frame_index = 0
            self.hit = False


        if self.dash_cooldown > 0:
            self.dash_cooldown -= 1

        # 2. Gravitasi
        if not self.dashing:
            self.vel_y += self.gravity
            self.y += self.vel_y

        # 3. Batas Lantai
        if self.y + self.lebar > 450:
            self.y = 450 - self.lebar
            self.vel_y = 0
            self.on_ground = True
            self.jump_count = 0
        else:
            self.on_ground = False
    #jmp
    def jump(self):
        # Double Jump
        if self.jump_count < 2:
            self.vel_y = self.jump_pow
            self.jump_count += 1
            self.on_ground = False

    def dash(self):
        if self.dash_cooldown == 0:
            self.dashing = True
            self.dash_duration = 15
            self.dash_cooldown = 30
    #damage
    def take_damage(self, dmg):
        self.hp -= dmg
        if self.hp < 0:
            self.hp = 0
    def update(self):
        self.body = pygame.Rect(self.x, self.y + 40, self.lebar, self.tinggi - 60)
        if self.hit_cooldown > 0:
            self.hit_cooldown -= 1
        if self.dashing:
            frames = self.dash_images
        elif self.attacking:
            frames = self.attack_images
        elif self.moving:
            frames = self.run_images
        else: 
            frames = self.idle_images

        if self.attack_cd > 0:
            self.attack_cd -= 1

        attack_width = 50

        if self.direction == 1:
            self.hitbox = pygame.Rect(self.x + self.lebar - 20, self.y + 40, attack_width, self.tinggi - 60)
        else:
            self.hitbox = pygame.Rect(self.x - attack_width + 20, self.y + 40, attack_width , self.tinggi - 60)
        self.frame_index += self.animasi_speed
        if self.frame_index >= len(frames):
            self.frame_index = 0
            if self.attacking:
                self.attacking = False
        self.anim = frames[int(self.frame_index)]


    def draw(self, screen):
        img = self.anim

        if self.direction == 1:
            screen.blit(self.anim, (self.x, self.y))
        else:
            flipped_anim = pygame.transform.flip(self.anim, True, False)
            screen.blit(flipped_anim, (self.x, self.y))
