from pygame import *
from Sprite import *
from konst import *
from random import randint, choice

import math 
class Putin(Sprite):
    def __init__(self, img, x, y, w, h, speed = SPEED_AMYR):
        super().__init__(img,x, y, w, h)
        self.speed = speed
        # self.hp = HP
        self.sbit = 0
    def update(self, delta):
        #движение путина
        keys_pressed = key.get_pressed()
        if keys_pressed[K_d] and self.rect.x < WIN_W - RAZM:
            self.rect.x += self.speed * delta
        if keys_pressed[K_a] and self.rect.x > 0:
            self.rect.x -= self.speed * delta  
        x, y = mouse.get_pos()
        nov_x, nov_y = x - self.rect.centerx, y - self.rect.centery
        # Вычисляем угол в градусах (Pygame вращает против  часовой стрелки, 0 - это направо)
        angle = math.degrees(math.atan2(-nov_y, nov_x)) - 90
        self.image = transform.rotate(self.orig, angle)
        self.rect = self.image.get_rect(center=self.rect.center)


