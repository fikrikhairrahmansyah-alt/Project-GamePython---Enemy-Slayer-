import pygame
from Settings import gravity

class Character:
    def __init__(self, x, y, lebar, tinggi):
        self.x = x
        self.y = y
        self.lebar = lebar
        self.tinggi = tinggi
        self.vel_y = 0
        self.gravity = gravity
        self.jump_pow = -6
        self.on_ground = False

    def gravitasi(self):
        self.vel_y += self.gravity
        self.y += self.vel_y

    def jump(self):
        if self.on_ground:
            self.vel_y = self.jump_pow
            self.on_ground = False

    def check_ground(self, ground):
        if self.y + self.tinggi > ground:
            self.y = ground - self.tinggi
            self.vel_y = 0
            self.on_ground = True

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 0, 0), (self.x, self.y, self.lebar, self.tinggi))