import pygame
from math import sin, cos, pi, atan2
class Missile(pygame.sprite.Sprite):
    def __init__(self,x,y,theta):
        pygame.sprite.Sprite.__init__(self)
        self.x = x
        self.y = y
        self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\bulletSand3_outline.png")
        self.image = pygame.transform.rotate(self.image,-90)
        self.rect = self.image.get_rect()
        self.theta = theta #angle in degrees
        self.angle = self.theta
        self.speed = 5
        self.dead = False
        
        
    def update(self):
        #update position of bullet
        self.x += self.speed * cos(self.theta * pi/180)
        self.y -= self.speed * sin(self.theta * pi/180)
        self.rect.center = (self.x,self.y)
        
        if not self.dead:
            self.time_e = pygame.time.get_ticks()
        
        
    def check_mouse(self,e):
        if e.type == pygame.MOUSEMOTION:
            #get delta x
            self.delta_x = self.x - e.pos[0]
            #get delta y
            self.delta_y = self.y - e.pos[1]
            #find phi
            phi = atan2(-self.delta_y,self.delta_x)
            self.angle = phi *180/pi +180
            
        
    def check_collide(self, target):
        collided_bull = pygame.sprite.spritecollide(self, target,0)
        if collided_bull:
            self.speed = 0
            self.dead = True
            
        
        
    def draw(self, screen):
        #update position of bullet
        self.update()
        
        if self.dead:
            self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\explosionSmoke4.png")
            self.image = pygame.transform.rotozoom(self.image, self.angle, 0.5)
            time_n = pygame.time.get_ticks()
            if self.dead and time_n - self.time_e >100:
                self.kill()
                
        rotate = pygame.transform.rotate(self.image,self.angle)
        self.rect = rotate.get_rect(center=(self.x,self.y))
        screen.blit(rotate, self.rect)
        
    def draw2(self,screen,player):
        if not self.dead:
            self.time_e = pygame.time.get_ticks()
        if self.dead:
            self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\explosionSmoke4.png")
            self.image = pygame.transform.rotozoom(self.image, self.angle, 0.5)
            time_n = pygame.time.get_ticks()
            if self.dead and time_n - self.time_e >100:
                self.kill()
        #put player to the screen
        offset_x = (screen.get_width() // 2) - player.rect.centerx
        offset_y = (screen.get_height() // 2) - player.rect.centery
        rotate = pygame.transform.rotate(self.image,self.angle)
        self.rect = rotate.get_rect(center=(self.x+offset_x,self.y+offset_y))
        self.rect.center = (self.x+offset_x,self.y+offset_y)
        screen.blit(rotate, self.rect)
        
class Big_Miss(pygame.sprite.Sprite):
    def __init__(self,x,y,theta):
        pygame.sprite.Sprite.__init__(self)
        self.x = x
        self.y = y
        self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\bulletRed2_outline.png")
        self.image = pygame.transform.rotate(self.image,-90)
        self.rect = self.image.get_rect()
        self.theta = theta #angle in degrees
        self.angle = self.theta
        self.speed = 4
        self.dead = False
        
        
    def update(self):
        #update position of bullet
        self.x += self.speed * cos(self.theta * pi/180)
        self.y -= self.speed * sin(self.theta * pi/180)
        self.rect.center = (self.x,self.y)
        
        if not self.dead:
            self.time_e = pygame.time.get_ticks()
        
        
    def check_mouse(self,e):
        if e.type == pygame.MOUSEMOTION:
            #get delta x
            self.delta_x = self.x - e.pos[0]
            #get delta y
            self.delta_y = self.y - e.pos[1]
            #find phi
            phi = atan2(-self.delta_y,self.delta_x)
            self.angle = phi *180/pi +180
            
        
    def check_collide(self, target):
        collided_bull = pygame.sprite.spritecollide(self, target,0)
        if collided_bull:
            self.speed = 0
            self.dead = True
            
        
        
    def draw(self, screen):
        #update position of bullet
        self.update()
        
        if self.dead:
            self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\explosionSmoke4.png")
            self.image = pygame.transform.rotozoom(self.image, self.angle, 3)
            time_n = pygame.time.get_ticks()
            if self.dead and time_n - self.time_e >100:
                self.kill()
                
        rotate = pygame.transform.rotate(self.image,self.angle)
        self.rect = rotate.get_rect(center=(self.x,self.y))
        screen.blit(rotate, self.rect)
        
    def draw2(self,screen,player):
        if not self.dead:
            self.time_e = pygame.time.get_ticks()
        if self.dead:
            self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\explosionSmoke4.png")
            self.image = pygame.transform.rotozoom(self.image, self.angle,1.5)
            time_n = pygame.time.get_ticks()
            if self.dead and time_n - self.time_e >100:
                self.kill()
        #put player to the screen
        offset_x = (screen.get_width() // 2) - player.rect.centerx
        offset_y = (screen.get_height() // 2) - player.rect.centery
        rotate = pygame.transform.rotate(self.image,self.angle)
        self.rect = rotate.get_rect(center=(self.x+offset_x,self.y+offset_y))
        self.rect.center = (self.x+offset_x,self.y+offset_y)
        screen.blit(rotate, self.rect)