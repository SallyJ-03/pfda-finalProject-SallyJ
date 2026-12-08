import pygame


class Button:

    def __init__(self, x, y, text, scale):
        self.button_img = pygame.image.load('ui_img/button_box.png').convert_alpha()
        self.width = self.button_img.get_width()
        self.height = self.button_img.get_height()
        
        self.image = pygame.transform.scale(self.button_img, (int(self.width*scale), int(self.height*scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.clicked = False
        self.text = text

    def draw(self, surface):
        action = False
        mouse_pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mouse_pos):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                action = True

        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False

        font = pygame.font.SysFont('arialblack', 40)
        TEXT_COL = (255, 255, 255)
        txt = font.render(self.text, True, TEXT_COL)        

        surface.blit(self.image, (self.rect.x, self.rect.y))
        surface.blit(txt, (self.rect.x + self.rect.width/2 - txt.get_rect().width/2, self.rect.y + self.rect.height/2 - txt.get_rect().height/2))

        return action


class Health_Bar:

    def __init__(self, x, y, w, h, max_hp, color='green', reverse=False):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.hp = max_hp
        self.max_hp = max_hp
        self.color = color
        self.reverse = reverse

    def draw(self, surface):
        ratio = self.hp / self.max_hp
        pygame.draw.rect(surface, color=(30, 30, 30), rect=(self.x, self.y, self.w, self.h))
        x_pos = self.x
        if self.reverse:
            x_pos = self.x + (self.w - self.w * ratio)
        pygame.draw.rect(surface, color=self.color, rect=(x_pos, self.y, self.w * ratio, self.h))

    def update(self, surface, new_hp):
        self.hp = new_hp
        self.draw(surface)