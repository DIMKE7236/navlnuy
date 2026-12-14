from pygame import *
class Area:
    def __init__(self, x = 40, y = 240, widh = 90, vusota = 200, color = None):
        self.rect = Rect(x, y, widh, vusota)
        self.fill_color = color

    def color(self, new_color):
        self.fill_color = new_color

    def fill(self, window):
        draw.rect(window, self.fill_color, self.rect)
        
    def set_text(self, text, frize=70, text_color=(0,0,0)):
        self.image = font.SysFont('freesansbold', frize).render(text, True, text_color)

    def draw(self, window, shift_x = 10, shift_y = 10, fill = False):
        if fill:
            self.fill(window)
        window.blit(self.image, (self.rect.x + shift_x, self.rect.y + shift_y))

    def collidepoint(self, x, y):
        return self.rect.collidepoint(x,y) 