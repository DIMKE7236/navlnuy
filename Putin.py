from pygame import *
from Sprite import *
from konst import *
from random import randint, choice

class Putin(Sprite):
    def __init__(self, img, x, y, w, h, speed = SPEED_BALL):
        super().__init__(img,x, y, w, h)
        self.speed = speed
        # self.hp = HP
        self.sbit = 0
    def update(self, delta, up, down):
        #движение путина
        keys_pressed = key.get_pressed()
        if keys_pressed[down] and self.rect.bottom < WIN_H:
            self.rect.y += self.speed * delta
        if keys_pressed[up] and self.rect.y > 0:
            self.rect.y -= self.speed * delta