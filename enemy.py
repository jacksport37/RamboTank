import pygame
from math import sin, cos, pi, atan2
from mambos import Missile, Big_Miss
from healthbar import HealthBar
from random import uniform, randint
class Enemy(pygame.sprite.Sprite):
    def __init__(self, size, missiles, num_e):
        pygame.sprite.Sprite.__init__(self)
        self.x = randint(0, size[0])
        self.y = randint(0, size[1])
        self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\tank_red.png")
        self.image = pygame.transform.rotate(self.image,90)
        self.rect = self.image.get_rect()
        self.theta = 0 #angle in degrees
        self.angle = 0 
        self.speedx = uniform(-0.5,0.5)
        self.speedy = uniform(-0.5,0.5)
        self.missiles = missiles
        self.ammo = 50
        self.ammo_delay = 1000 #in ms, delay before I get ammo again
        self.t_ammo = 0
        self.hb = HealthBar()
        self.num_e = num_e
        self.dead = False
        self.timer = 0
        
        
        
    def update(self):
        #update position of tank
        self.x += self.speedx 
        self.y += self.speedy
        if self.x < 0:
            self.x = 5
        if self.x >= 640:
            self.x = 635
        if self.y < 0:
            self.y = 5
        if self.y >= 640:
            self.y = 635
        self.timer += 1
        if self.timer >= 300:
            self.speedx = uniform(-0.5,0.5)
            self.speedy = uniform(-0.5,0.5)
            self.timer = 0
        elif 270 < self.timer < 300:
            self.speedx = 0
            self.speedy = 0
            

            
        if self.hb.health <= 0:
            self.dead = True
            
        if not self.dead:
            self.time_e = pygame.time.get_ticks()
            
            
    def follow_player(self, playerx, playery):
        #get delta x
        self.delta_x = playerx - self.x
        #get delta y
        self.delta_y = playery - self.y
        if self.delta_y and self.delta_x != 0:
            phi = atan2(-self.delta_y,self.delta_x)
            self.angle = phi *180/pi
        
        
        
        
    
    def shoot(self):
        pygame.mixer.init()
        bang = pygame.mixer.Sound(r"bbc_gunfire---_07034223-[AudioTrimmer.com].mp3")
        if randint(0,1000) < 5 and self.ammo >= 1:
            missile = Missile(self.x,self.y,self.angle)
            missile.speed = 3
            self.missiles.add(missile)
            self.ammo -= 1
            pygame.mixer.Sound.play(bang)
    
    
    def check_collide(self, bullet):
        hit = pygame.sprite.spritecollide(self, bullet,0)
        if hit:
            self.hb.increment(-5)

        
    
        
    def draw(self,screen,player):
        #put player to the screen
        offset_x = (screen.get_width() // 2) - player.rect.centerx
        offset_y = (screen.get_height() // 2) - player.rect.centery
        
        self.update()
        
        if self.dead:
            self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\explosionSmoke3.png")
            self.image = pygame.transform.rotate(self.image, self.angle)
            time_n = pygame.time.get_ticks()
            if self.dead and time_n - self.time_e >500:
                self.kill()
    
        rotate = pygame.transform.rotate(self.image,self.angle)
        self.rect = rotate.get_rect(center=(self.x+offset_x,self.y+offset_y))
        self.rect.center = (self.x+offset_x,self.y+offset_y)
        screen.blit(rotate, self.rect)
        
        #now blit the healthbar
        self.hb.update()
        self.hb.rect.midtop = self.rect.midbottom
        self.hb.rect.y += 10
        screen.blit(self.hb.image, self.hb.rect)


#Stronger Enemy #########################################################################################################################
class Big_Enemy(pygame.sprite.Sprite):
    def __init__(self, size, missiles, num_e):
        pygame.sprite.Sprite.__init__(self)
        self.x = randint(0, size[0])
        self.y = randint(0, size[1])
        self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\tank_bigRed.png")
        self.image = pygame.transform.rotate(self.image,90)
        self.rect = self.image.get_rect()
        self.theta = 0 #angle in degrees
        self.angle = 0 
        self.speedx = 0
        self.speedy = 0
        self.missiles = missiles
        self.ammo = 120
        self.ammo_delay = 1000 #in ms, delay before I get ammo again
        self.t_ammo = 0
        self.hb = HealthBar()
        self.num_e = num_e
        self.dead = False
        self.timer = 0
        
        
    def update(self):
        #update position of tank
        self.x += self.speedx 
        self.y += self.speedy
        if self.x < 0:
            self.x = 5
        if self.x >= 640:
            self.x = 635
        if self.y < 0:
            self.y = 5
        if self.y >= 640:
            self.y = 635
        self.timer += 1
        if self.timer >= 300:
            self.speedx = uniform(-0.75,0.75)
            self.speedy = uniform(-0.75,0.75)
            self.timer = 0
        elif 270 < self.timer < 300:
            self.speedx = 0
            self.speedy = 0

            
        if self.hb.health <= 0:
            self.dead = True
            
        if not self.dead:
            self.time_e = pygame.time.get_ticks()
            
            
    def follow_player(self, playerx, playery):
        #get delta x
        self.delta_x = playerx - self.x
        #get delta y
        self.delta_y = playery - self.y
        if self.delta_y and self.delta_x != 0:
            phi = atan2(-self.delta_y,self.delta_x)
            self.angle = phi *180/pi  
        
    def shoot(self):
        pygame.mixer.init()
        bang = pygame.mixer.Sound(r"bbc_gunfire---_07034223-[AudioTrimmer.com].mp3")
        if randint(0,600) < 10 and self.ammo >= 1:
            missile = Missile(self.x,self.y,self.angle)
            missile.speed = 2
            self.missiles.add(missile)
            self.ammo -= 1
            pygame.mixer.Sound.play(bang)
    
    
    def check_collide(self, bullet):
        hit = pygame.sprite.spritecollide(self, bullet,0)
        if hit:
            self.hb.increment(-3.5)
            
    
        
    def draw(self,screen,player):
        #put player to the screen
        offset_x = (screen.get_width() // 2) - player.rect.centerx
        offset_y = (screen.get_height() // 2) - player.rect.centery
        
        self.update()
        
        if self.dead:
            self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\explosionSmoke3.png")
            self.image = pygame.transform.rotate(self.image, self.angle)
            time_n = pygame.time.get_ticks()
            if self.dead and time_n - self.time_e >500:
                self.kill()
    
        rotate = pygame.transform.rotate(self.image,self.angle)
        self.rect = rotate.get_rect(center=(self.x+offset_x,self.y+offset_y))
        self.rect.center = (self.x+offset_x,self.y+offset_y)
        screen.blit(rotate, self.rect)
        
        #now blit the healthbar
        self.hb.update()
        self.hb.rect.midtop = self.rect.midbottom
        self.hb.rect.y += 10
        screen.blit(self.hb.image, self.hb.rect)
        
        
#Strongest Enemy #########################################################################################################################
class Biggest_Enemy(pygame.sprite.Sprite):
    def __init__(self, size, missiles, num_e):
        pygame.sprite.Sprite.__init__(self)
        self.x = randint(0, size[0])
        self.y = randint(0, size[1])
        self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\tank_darkLarge.png")
        self.image = pygame.transform.rotate(self.image,90)
        self.rect = self.image.get_rect()
        self.theta = 0 #angle in degrees
        self.angle = 0 
        self.speedx = 0
        self.speedy = 0
        self.missiles = missiles
        self.ammo = 120
        self.ammo_delay = 1000 #in ms, delay before I get ammo again
        self.t_ammo = 0
        self.hb = HealthBar()
        self.num_e = num_e
        self.dead = False
        self.timer = 0
        
        
    def update(self):
        #update position of tank
        self.x += self.speedx 
        self.y += self.speedy
        if self.x < 0:
            self.x = 5
        if self.x >= 640:
            self.x = 635
        if self.y < 0:
            self.y = 5
        if self.y >= 640:
            self.y = 635
        self.timer += 1
        if self.timer >= 300:
            self.speedx = uniform(-1,1)
            self.speedy = uniform(-1,1)
            self.timer = 0
        elif 270 < self.timer < 300:
            self.speedx = 0
            self.speedy = 0

            
        if self.hb.health <= 0:
            self.dead = True
            
        if not self.dead:
            self.time_e = pygame.time.get_ticks()
            
            
    def follow_player(self, playerx, playery):
        #get delta x
        self.delta_x = playerx - self.x
        #get delta y
        self.delta_y = playery - self.y
        if self.delta_y and self.delta_x != 0:
            phi = atan2(-self.delta_y,self.delta_x)
            self.angle = phi *180/pi  
        
    def shoot(self):
        pygame.mixer.init()
        bang = pygame.mixer.Sound(r"bbc_gunfire---_07034223-[AudioTrimmer.com].mp3")
        if randint(0,1000) < 10 and self.ammo >= 1:
            missile = Big_Miss(self.x,self.y,self.angle)
            missile.speed = 2
            self.missiles.add(missile)
            self.ammo -= 1
            pygame.mixer.Sound.play(bang)
    
    
    def check_collide(self, bullet):
        hit = pygame.sprite.spritecollide(self, bullet,0)
        if hit:
            self.hb.increment(-0.25)
            
    
        
    def draw(self,screen,player):
        #put player to the screen
        offset_x = (screen.get_width() // 2) - player.rect.centerx
        offset_y = (screen.get_height() // 2) - player.rect.centery
        
        self.update()
        
        if self.dead:
            self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\explosionSmoke3.png")
            self.image = pygame.transform.rotate(self.image, self.angle)
            time_n = pygame.time.get_ticks()
            if self.dead and time_n - self.time_e >500:
                self.kill()
    
        rotate = pygame.transform.rotate(self.image,self.angle)
        self.rect = rotate.get_rect(center=(self.x+offset_x,self.y+offset_y))
        self.rect.center = (self.x+offset_x,self.y+offset_y)
        screen.blit(rotate, self.rect)
        
        #now blit the healthbar
        self.hb.update()
        self.hb.rect.midtop = self.rect.midbottom
        self.hb.rect.y += 10
        screen.blit(self.hb.image, self.hb.rect)