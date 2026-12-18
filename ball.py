from pygame import *
from Sprite import *
from konst import *
from random import randint, choice

class Ball(Sprite):
    def __init__(self, img, w, h, speed = SPEED_BALL):
        super().__init__(img,0, 0, w, h)
        self.speed = speed
        self.reset()
    def update(self, delta):
        self.rect.x += self.speed_x * delta
        self.rect.y += self.speed_y * delta
        if self.rect.y <= 0:
            self.speed_y = self.speed
        if self.rect.bottom >= WIN_H:
            self.speed_y = -self.speed  
        if self.rect.x <= 0:
            self.speed_x = self.speed  
        if self.rect.right >= WIN_W:
            self.speed_x = -self.speed 
    def reset(self ):
        self.sbit = 0
        self.speed_x = self.speed * choice((-1, 1))
        self.speed_y = self.speed * choice((-1, 1))
        self.rect.centerx = WIN_W // 2
        self.rect.centery = WIN_H // 2