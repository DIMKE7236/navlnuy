from pygame import *
from time import time as timer
from random import randint, choice
from Area import *
from Putin import *

init()

#окно
window = display.set_mode((WIN_W,WIN_H))
display.set_caption('кот против собак ')
#объекты
putinground = Sprite('PTN/putin-win.gif', 0, 0, WIN_W, WIN_H)
putin = Putin('PTN/putin-win.gif', 0, WIN_H - RAZM, RAZM, RAZM)

putin.rect.centerx = WIN_W // 2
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
    #закрывание на крестик
    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == MOUSEBUTTONDOWN and e.button == 1:
            x, y = e.pos

    #обновление экрана
    display.update()