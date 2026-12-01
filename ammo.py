import pygame
from random import randint


class Ammo_Box(pygame.sprite.Sprite):
    def __init__(self, size, num_box):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\crateMetal.png")
        self.x = randint(0, size[0])
        self.y = randint(0, size[1])
        self.rect = self.image.get_rect(center = (self.x, self.y))
        self.retrieved = False
        self.time_e = 0
        self.width, self.height = size
        self.num_box = num_box


        
    def retrieve(self):
        if not self.retrieved:
            self.time_e = pygame.time.get_ticks()
            self.retrieved = True
            
    def update(self, screen, player):
        offset_x = (screen.get_width() // 2) - player.rect.centerx
        offset_y = (screen.get_height() // 2) - player.rect.centery
        screen.blit(self.image, (self.x+offset_x,self.y+offset_y))
        self.rect.center = (self.x+offset_x,self.y+offset_y)
        time_n = pygame.time.get_ticks()
        if self.retrieved and time_n - self.time_e >500:
            self.kill()
            
class Health_Box(pygame.sprite.Sprite):
    def __init__(self, size, num_box):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\crateWood.png")
        self.x = randint(0, size[0])
        self.y = randint(0, size[1])
        self.rect = self.image.get_rect(center = (self.x, self.y))
        self.retrieved = False
        self.time_e = 0
        self.width, self.height = size
        self.num_box = num_box


        
    def retrieve(self):
        if not self.retrieved:
            self.time_e = pygame.time.get_ticks()
            self.retrieved = True
            
    def update(self, screen, player):
        offset_x = (screen.get_width() // 2) - player.rect.centerx
        offset_y = (screen.get_height() // 2) - player.rect.centery
        screen.blit(self.image, (self.x+offset_x,self.y+offset_y))
        self.rect.center = (self.x+offset_x,self.y+offset_y)
        time_n = pygame.time.get_ticks()
        if self.retrieved and time_n - self.time_e >500:
            self.kill()
