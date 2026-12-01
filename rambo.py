import pygame
from math import sin, cos, pi, atan2
from mambos import Missile, Big_Miss
from healthbar import HealthBar
from random import uniform
class Player(pygame.sprite.Sprite):
    def __init__(self,x,y, missiles, ammo, box, hbox):
        pygame.sprite.Sprite.__init__(self)
        self.x = x
        self.y = y
        self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\tank_blue.png")
        self.image = pygame.transform.rotate(self.image,90)
        self.rect = self.image.get_rect()
        self.theta = 0 #angle in degrees
        self.angle = 0 
        self.speedx = 0
        self.speedy = 0
        self.missiles = missiles
        self.ammo = ammo
        self.box = box
        self.hbox = hbox
        self.ammo_delay = 1000 #in ms, delay before I get ammo again
        self.t_ammo = 0
        self.hb = HealthBar()
        self.kills = 0
        self.dead = False
        self.money = 0
        
        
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
            
        #there is a chance we lose health. uniform is the function that can randomly drain health (tests if it works)
        #if uniform(0,1000)<60:
            #self.hb.increment(-2)
        if self.hb.health <= 0:
            self.dead = True
        if not self.dead:
            self.time_e = pygame.time.get_ticks()    
        
    def check_key(self):
        #make holding a key create fixed movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_d]:
            self.speedx = 1
        elif keys[pygame.K_a] == 0:
            self.speedx = 0
            
        if keys[pygame.K_a]:
            self.speedx = -1
        elif keys[pygame.K_d] == 0:
            self.speedx = 0
            
        if keys[pygame.K_w]:
            self.speedy = -1
        elif keys[pygame.K_s] == 0:
            self.speedy = 0
            
        if keys[pygame.K_s]:
            self.speedy = 1
        elif keys[pygame.K_w] == 0:
            self.speedy = 0
            
        
    def check_mouse(self,e):
        if e.type == pygame.MOUSEMOTION:
            #get delta x
            self.delta_x = self.x - e.pos[0]
            #get delta y
            self.delta_y = self.y - e.pos[1]
            if self.delta_y and self.delta_x != 0:
                phi = atan2(-self.delta_y,self.delta_x)
                self.angle = phi *180/pi +180 
                
            
        if e.type == pygame.MOUSEBUTTONDOWN:
            pygame.mixer.init()
            bang = pygame.mixer.Sound(r"bbc_gunfire---_07034223-[AudioTrimmer.com].mp3")
            if self.ammo >= 1 and self.money < 15:
                missile = Missile(self.x,self.y,self.angle)
                self.missiles.add(missile)
                print(f'Ammo: {self.ammo}')
                self.ammo -= 1
                pygame.mixer.Sound.play(bang)
            elif self.ammo >= 1 and self.money >= 15:
                missile = Big_Miss(self.x,self.y,self.angle)
                self.missiles.add(missile)
                print(f'Ammo: {self.ammo}')
                self.ammo -= 1
                pygame.mixer.Sound.play(bang)
            else:
                print(f'Ammo: {self.ammo}')
                print('you are out of ammo!')
    
    def check_collide(self, bad_bullets):
        collided_box = pygame.sprite.spritecollide(self, self.box,0)
        t_now = pygame.time.get_ticks()
        
        if collided_box and t_now-self.t_ammo>self.ammo_delay:
            self.ammo +=25
            print(f'Ammo: {self.ammo}')
            self.t_ammo = t_now
        hit = pygame.sprite.spritecollide(self, bad_bullets,0)
        if hit:
            self.hb.increment(-1)
        #health box pickup    
        collided_hbox = pygame.sprite.spritecollide(self, self.hbox,0)
        t_hnow = pygame.time.get_ticks()
        
        if collided_hbox and t_hnow-self.t_ammo>self.ammo_delay:
            self.hb.health +=25
            print('Gained 25 hp')
            self.t_ammo = t_now
    
        
    def draw(self,screen):
        #put player to the screen
        self.update()
        if self.dead:
            self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\explosionSmoke3.png")
            self.image = pygame.transform.rotate(self.image, self.angle)
            time_n = pygame.time.get_ticks()
            if time_n - self.time_e >500:
                self.kill()
        rotate = pygame.transform.rotate(self.image,self.angle)
        self.rect = rotate.get_rect(center=(self.x,self.y))
        self.rect.center = (self.x,self.y)
        self.rect.centerx = self.x
        self.rect.centery = self.y
        screen.blit(rotate, self.rect)
        
        #now blit the healthbar
        self.hb.update()
        self.hb.rect.midtop = self.rect.midbottom
        self.hb.rect.y += 10
        screen.blit(self.hb.image, self.hb.rect)
        
        
        
        
        
        
        
        