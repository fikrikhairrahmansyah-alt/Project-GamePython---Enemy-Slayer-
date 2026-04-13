import pygame
import os
import random
from Settings import LEBAR, TINGGI, gravity
from Character import Character

class Enemy(Character):
    def __init__(self, x, y, lebar, tinggi):
        super().__init__(x, y, lebar, tinggi)
        self.x = x
        self.y = y
        self.lebar = lebar
        self.tinggi = tinggi
        self.image = pygame.image.load("./assets/images/IdleM.png")
        self.image = pygame.transform.scale(self.image, (lebar, tinggi))    
        self.run_images = [
            pygame.transform.scale(pygame.image.load("./assets/images/E-Run.png"), (lebar, tinggi)),
            pygame.transform.scale(pygame.image.load("./assets/images/E-Run2.png"), (lebar, tinggi)),
            pygame.transform.scale(pygame.image.load("./assets/images/E-Run3.png"), (lebar, tinggi)),
            pygame.transform.scale(pygame.image.load("./assets/images/E-Run4.png"), (lebar, tinggi))
        ]
        self.hit_images = [
            pygame.transform.scale(pygame.image.load("./assets/images/E-Hit.png"), (lebar, tinggi)),
            pygame.transform.scale(pygame.image.load("./assets/images/E-Hit2.png"), (lebar, tinggi))
        ] 
        self.hit = False
        self.vel_x = 0
        self.frame_index = 0
        self.animasi_speed = 0.1
        self.anim = self.run_images[self.frame_index]
        self.speed = 3
        self.direction = 1 
        self.knockback = 8
        self.hp = 1
        self.dead = False
        self.respawn_timer = 0
        # self.alive = True
        self.rect = pygame.Rect(self.x, self.y, self.lebar, self.tinggi)
    def move(self):
        self.x += self.speed * self.direction

    def respawn(self):
        self.x = random.randint(350, 800)
        self.y = 300

        self.hp = 1
        self.dead = False
        self.hit = False

        self.rect.topleft = (self.x, self.y)


    def update(self):
        self.x += self.vel_x
        self.vel_x *= 0.3
        
        if not self.hit:
            self.x += self.speed * self.direction
        
        if self.x > 800: 
            self.direction = -1
        elif self.x <350:
            self.direction = 1
        #animasi
        if self.hit:
            frames = self.hit_images
        else:
            frames = self.run_images

        self.frame_index += self.animasi_speed

        if self.frame_index >= len(frames):
            self.frame_index = 0
            if self.hit:
                self.hit = False

        self.anim = frames[int(self.frame_index)]
        self.rect.topleft = (self.x, self.y)
        

    def draw(self, screen):
        img = self.anim
        
        if self.direction == 1:
            img = pygame.transform.flip(img, True, False)
        screen.blit(img, (self.x, self.y))

        