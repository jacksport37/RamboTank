import pygame
#make a healthbar for the players or enemies        
class HealthBar():
    def __init__(self):
        self.w = 100
        self.h = 10
        self.image = pygame.Surface((self.w,self.h))
        self.red = (255,50,50)
        self.green = (50,255,50)
        self.image.fill(self.red)
        self.rect = self.image.get_rect()
        self.health = 100 #percent
        self.update()
        
        
    def increment(self, amount):
        if self.health + amount <= 0:
            self.health = 0
        elif self.health > 100:
            self.health = 100
        else:
            self.health += amount
        
        self.update()
        
    def update(self):
        #set the green amount on bar
        green_w = self.health/100 *self.w
        green_h = self.h
        #draw red
        self.image.fill(self.red)
        green_image = pygame.Surface((green_w,green_h))
        green_image.fill(self.green)
        #blit it onto a self.image
        self.image.blit(green_image,(0,0))



        