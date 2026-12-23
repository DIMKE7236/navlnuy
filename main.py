from pygame import *
from time import time as timer
from random import randint, choice
from Area import *
from Putin import *
from ball import *

init()

#окно
window = display.set_mode((WIN_W,WIN_H))
display.set_caption('кот против собак ')
#объекты
knopka = Area(WIN_W // 2, 10, 360, 70, GREEN)
putinground = Sprite('PTN/putin-win.gif', 0, 0, WIN_W, WIN_H)
putin = Putin('PTN/putinforma.jpg', WIN_W - RAZM, 0, RAZM, RAZM_H)
zelua = Ball('PTN/ball_lenskua.jpg', RAZM, RAZM)
trump = Putin('PTN/trumpforma.png', 0, 0, RAZM, RAZM_H)

putin.rect.centery = WIN_H // 2
trump.rect.centery = WIN_H // 2
#звуки
mixer.init()
mixer.music.load('PTN/pobeda.mp3')
mixer.music.set_volume(8)
mixer.music.play(-1)
#FPS
last_time = timer()
new_time = timer()

#запуск игры
game = True

#текст
shrift = font.SysFont('freesansbold', 70)
text1 = shrift.render('Вы победили', True, BLACK)
finish = False
while game:
    if not finish:
            
        #таймеры
        last_time = new_time
        new_time = timer()
        delta = new_time - last_time
        putinground.draw(window)
        knopka.set_text(f"{trump.sbit}:{putin.sbit}", 30, WHITE)
        knopka.draw(window)
        putin.draw(window)
        trump.draw(window)
        zelua.draw(window)
        #Движуха
        putin.update(delta, K_UP, K_DOWN)
        trump.update(delta, K_w, K_s)
        zelua.update(delta)
        #переговоры
        if sprite.collide_rect(putin, zelua):
            zelua.speed_x = - zelua.speed
        if sprite.collide_rect(trump, zelua):
                zelua.speed_x = + zelua.speed
        #морковь двигается
        if zelua.rect.x <= 0:
            zelua.reset()
            putin.sbit += 1 
        if zelua.rect.right >= WIN_W:
            zelua.reset()
            trump.sbit += 1
        #проигрышь трампа
        if putin.sbit == PUTIN_WIN:
            knopka.set_text('Россия, Путин, Победа', text_color= WHITE)
            finish = True
        if trump.sbit == PUTIN_WIN:
            knopka.set_text('лаки победа', text_color= WHITE)
            finish = True
    else:
        knopka.draw(window)
    #закрывание на крестикswd
    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == MOUSEBUTTONDOWN and e.button == 1:
            x, y = e.pos
            if finish:
                if knopka.collidepoint(x, y):
                    putin.sbit = 0
                    trump.sbit = 0
                    putin.rect.centery = WIN_H // 2
                    trump.rect.centery = WIN_H // 2
                    zelua.reset()
                    finish = False
    #обновление экрана
    display.update()