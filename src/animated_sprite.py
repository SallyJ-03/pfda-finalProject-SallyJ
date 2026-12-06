import pygame


class Sprite:

    def __init__(self, sheet, width, height):
        self.sheet = sheet
        self.width = width
        self.height = height

    def get_image(self, frame):
        image = pygame.Surface((self.width, self.height)).convert_alpha
        image.blit(self.sheet, (0, 0), ((frame*width), 0, ()))