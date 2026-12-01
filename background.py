import pygame
from random import randint
class Background:
    def __init__(self, size, ts, player):
        self.size = size
        self.ts = ts
        self.player = player
        #grass tile
        g = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\tileGrass1.png")
        #border tile grass to sand
        bg2s = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\tileGrass_transitionE.png")
        #border tile grass to sand
        bs2g = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\tileGrass_transitionW.png")
        #border tile grass to sand
        vbg2s = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\tileGrass_transitionS.png")
        #border tile grass to sand
        vbs2g = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\tileGrass_transitionN.png")
        #sand tile
        s = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\tileSand1.png")
        
        
        self.tile_matrix = [
            [g,g,g,g,g,bg2s,s,s,s,s],
            [g,g,g,g,g,bg2s,s,s,s,bs2g],
            [g,g,g,g,g,bg2s,s,s,s,g],
            [vbg2s,vbg2s,vbg2s,vbg2s,vbg2s,s,s,s,bs2g,g],
            [s,s,s,s,s,s,s,bs2g,g,g],
            [vbs2g,vbs2g,vbs2g,vbs2g,vbs2g,s,s,s,bs2g,g],
            [g,g,g,g,g,bg2s,s,s,s,g],
            [g,g,g,g,g,bg2s,s,s,s,bs2g],
            [vbg2s,s,vbg2s,g,g,bg2s,s,s,s,s],
            [s,s,s,bs2g,g,bg2s,s,s,s,s],
        ]
        self.i = 0

    def make_bg(self):
        self.bg = pygame.Surface(self.size)
        
        for r in range(len(self.tile_matrix)):
            for c in range(len(self.tile_matrix[r])):
                self.bg.blit(self.tile_matrix[r][c], (c*self.ts, r*self.ts))
                             
        self.rect = self.bg.get_rect()
        return self.bg

    
    def draw(self,screen):
        offset_x = (screen.get_width() // 2) - self.player.rect.centerx
        offset_y = (screen.get_height() // 2) - self.player.rect.centery
        screen.blit(self.bg, (offset_x,offset_y))
        #Make the player not run off the background
        if self.player.x <= offset_x:
            self.player.x = offset_x
        if self.player.y <= offset_y:
            self.player.y = offset_y
        if self.player.x >= offset_x+640:
            self.player.x = 480
        if self.player.y >= offset_y+640:
            self.player.y = 480

        
class Tree(pygame.sprite.Sprite):
    def __init__(self,size,num_tree):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\treeGreen_large.png")
        self.x = randint(0, size[0])
        self.y = randint(0, size[1])
        self.rect = self.image.get_rect(center = (self.x, self.y))
        self.width, self.height = size
        self.num_tree = num_tree
        
    def update(self, screen, player):
        offset_x = (screen.get_width() // 2) - player.rect.centerx
        offset_y = (screen.get_height() // 2) - player.rect.centery
        screen.blit(self.image, (self.x+offset_x,self.y+offset_y))
        self.rect.center = (self.x+offset_x,self.y+offset_y)
        
class Explosion(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\explosionSmoke3.png")
        self.image = pygame.transform.scale_by(self.image, 2)
        self.rect = self.image.get_rect()
        self.x = x - 50
        self.y = y - 20
        self.rect = self.image.get_rect(center = (self.x, self.y))
        

        
    def update(self, screen, player):
        self.time_e = pygame.time.get_ticks()
        offset_x = (screen.get_width() // 2) - player.rect.centerx
        offset_y = (screen.get_height() // 2) - player.rect.centery
        if self.time_e >700:
            self.kill()
        screen.blit(self.image, (self.x+offset_x,self.y+offset_y))
        self.rect.center = (self.x+offset_x,self.y+offset_y)        



class Barrel(pygame.sprite.Sprite):
    def __init__(self,size,num_bar,boom):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(r"kenney_top-down-tanks-remastered\PNG\Default size\barrelBlack_side.png")
        self.x = randint(0, size[0])
        self.y = randint(0, size[1])
        self.rect = self.image.get_rect(center = (self.x, self.y))
        self.width, self.height = size
        self.num_bar = num_bar
        self.dead = False
        self.explode = boom
        
        
    def check_collide(self, bullet):
        hit = pygame.sprite.spritecollide(self, bullet,0)
        if hit:
            self.dead = True
        
        
    
    def update(self, screen, player):
        if not self.dead:
            self.time_e = pygame.time.get_ticks()
        offset_x = (screen.get_width() // 2) - player.rect.centerx
        offset_y = (screen.get_height() // 2) - player.rect.centery
        if self.dead:
            boomed = Explosion(self.x,self.y)
            self.explode.add(boomed)
            time_n = pygame.time.get_ticks()
            if self.dead and time_n - self.time_e >700:
                self.kill()
        screen.blit(self.image, (self.x+offset_x,self.y+offset_y))
        self.rect.center = (self.x+offset_x,self.y+offset_y)
        

