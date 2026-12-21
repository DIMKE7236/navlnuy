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
putinground = Sprite('PTN/putin-win.gif', 0, 0, WIN_W, WIN_H)
putin = Putin('PTN/putinforma.jpg', WIN_W - RAZM, 0, RAZM, RAZM)
zelua = Ball('PTN/ball_lenskua.jpg', RAZM, RAZM)
trump = Putin('PTN/trumpforma.png', 0, 0, RAZM, RAZM)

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
    #таймеры
    last_time = new_time
    new_time = timer()
    delta = new_time - last_time
    putinground.draw(window)
    putin.draw(window)
    trump.draw(window)
    zelua.draw(window)
    #Движуха
    putin.update(delta, K_UP, K_DOWN)
    trump.update(delta, K_w, K_s)
    zelua.update(delta)
    #закрывание на крестикswd
    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == MOUSEBUTTONDOWN and e.button == 1:
            x, y = e.pos

    #обновление экрана
    display.update()