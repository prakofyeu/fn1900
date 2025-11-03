import pygame

from settings import *

class Button:
    def __init__(self, x, y, size, text, text_size, bg_color, text_color):
        self.x = x
        self.y = y
        self.width = size[0]
        self.height = size[1]
        self.text = text
        self.text_size = text_size
        self.font = pygame.font.Font(None, self.text_size)
        self.bg_color = bg_color
        self.text_color = text_color
        self.hitbox = pygame.Rect(x, y, self.width, self.height)


    def draw(self, screen):
        pygame.draw.rect(screen, self.bg_color, self.hitbox, border_radius=20)
        text_image = self.font.render(self.text, True, self.text_color)
        screen.blit(text_image, (self.x+TEXT_PADX, self.y+TEXT_PADY))


