import pygame
from background import Background, Tree, Barrel
from rambo import Player
from enemy import Enemy, Big_Enemy, Biggest_Enemy
from mambos import Missile, Big_Miss
from ammo import Ammo_Box, Health_Box
import time


#define constants
TS = 64
WIDTH = 10*TS
HEIGHT = 10*TS
SIZE = (WIDTH, HEIGHT)

pygame.init()
screen = pygame.display.set_mode(SIZE)
clock = pygame.time.Clock()
start_time = 0



#make missiles
missile_group = pygame.sprite.Group()
bad_missiles = pygame.sprite.Group()
bad_BMG = pygame.sprite.Group()

#ammo boxes
ammo_box = pygame.sprite.Group()
num_box = [2]

#health boxes
health_box = pygame.sprite.Group()
num_hbox = [2]

#barrels that explode
dynamite = pygame.sprite.Group()
num_boom = [3]
explosions = pygame.sprite.Group()


#make the player
players = pygame.sprite.Group()
num_player = [1]

tank = Player(320,320,missile_group,25, ammo_box, health_box)

#make enemies
grunts = pygame.sprite.Group()
num_grunts = [5]


#make intro screen
intro_bg = pygame.Surface(SIZE)
intro_bg.fill((38,83,43))

#load font
fun = pygame.font.Font('TC.ttf', size=75)
###render the title (surface)
title_surface = fun.render('RamboTank', 1, (255,255,255))
title_rect = title_surface.get_rect()
title_rect.center = (WIDTH/2, HEIGHT/2-50)
title_box = pygame.Surface((560, 100))
title_box.fill((200,100,50))

##subtext for title
fun2 = pygame.font.Font('TC.ttf', size=30)
title_subtext = fun2.render('Click Anywhere to Begin', 1, (255,255,255))
title_subtext_rect = title_subtext.get_rect()
title_subtext_rect.center = (WIDTH/2, HEIGHT/2-50)
sub_box = pygame.Surface((470, 60))
sub_box.fill((200,100,50))

##rambo himself for the title screen
j_rambo = pygame.image.load(r"Rambo_1-rambo-tv-show.w529.h529.webp")

#music and sound load
pygame.mixer.init()
pygame.mixer.music.load(r"Hanging On.mp3")
pygame.mixer.music.play(-1)

#INTRO SCREEN LOOP ##############################################################################################################################
running = 1
quit_flag = 0
while running:
    #blit the bg
    screen.blit(intro_bg,(0,0))
    #blit the title to the screen
    screen.blit(title_box,(title_rect[0]-20,title_rect[1]-190))
    screen.blit(sub_box,(title_subtext_rect[0]-10,title_subtext_rect[1]+280))
    screen.blit(title_surface, (title_rect[0],title_rect[1]-170))
    screen.blit(title_subtext, (title_subtext_rect[0],title_subtext_rect[1]+300))
    screen.blit(j_rambo, (140,160))
    pygame.display.flip()
    events = pygame.event.get()
    for e in events:
        if e.type == pygame.QUIT:
            running = 0
            quit_flag = 1
        if e.type == pygame.KEYDOWN:
            running = 0
        if e.type == pygame.MOUSEBUTTONDOWN:
            running = 0

#music switch it up
pygame.mixer.music.stop()
pygame.mixer.music.unload()

if quit_flag == 1:
    pygame.quit()
    
pygame.mixer.music.load(r"03. The Imp's Song.mp3")
pygame.mixer.music.play(-1)
#get bg
bg = Background(SIZE,TS,tank)
bg.make_bg()
#trees for bg
trees = pygame.sprite.Group()
num_trees = [30]


#HUD font
fun3 = pygame.font.SysFont(None, size=30)
#HUD box
hud_box = pygame.Surface((560, 100))
hud_box.fill((200,100,50))
hud_box2 = pygame.Surface((300, 50))
hud_box2.fill((200,100,50))
#MAIN GAME LOOP #########################################################################################################################
running = 1
quit_flag = 0
while running:
    screen.fill((49,87,44))
    bg.draw(screen)
    #blit the player
    for p in range(len(players), num_player[0]):
        players.add(tank)
    for p in players:    
        p.draw(screen)
        p.update()
        if p.check_collide(bad_missiles):
            p.hb.increment(-5)
        
    #blit the enemies
    grunts.update()
    for i in range(len(grunts), num_grunts[0]):
        t_now4 = pygame.time.get_ticks()
        if t_now4>5000:
            grunts.add(Enemy(SIZE, bad_missiles, num_grunts))
            t_now4 = 0
    for g in grunts:
        g.update()
        g.draw(screen, tank)
        g.check_collide(missile_group)
        g.follow_player(tank.rect.centerx,tank.rect.centery)
        g.shoot()
        
    if len(grunts) < 5:
        t_nowk = pygame.time.get_ticks()
        t_k = 0
        if t_nowk-t_k>5000:
            tank.kills += 1
            tank.money += 1
            print(f'Kills: {tank.kills}')
            t_k = t_nowk

    #draw missiles
    #update missiles
    for m in missile_group:
        m.add(missile_group)
        m.update()
        m.draw(screen)
        m.check_collide(grunts)
        if m.x < 0 or m.x > WIDTH or m.y < 0 or m.y > HEIGHT:
            missile_group.remove(m)
    for b in bad_missiles:
        b.add(bad_missiles)
        b.update()
        b.draw2(screen, tank)
        b.check_collide(players)
        if b.x < 0 or b.x > WIDTH or b.y < 0 or b.y > HEIGHT:
            bad_missiles.remove(b)
            
            
    #make ammo boxes
    ammo_box.update(screen,tank)
    ammo_grab = pygame.sprite.spritecollide(tank, ammo_box,0)
    for g in ammo_grab:
        g.retrieve()
    for a in ammo_box:
        a.update(screen,tank)
            
    #make health boxes
    health_box.update(screen,tank)
    health_grab = pygame.sprite.spritecollide(tank, health_box,0)
    for h in health_grab:
        h.retrieve()
    for e in health_box:
        e.update(screen,tank)
            
        
    for i in range(len(ammo_box), num_box[0]):
        t_now = pygame.time.get_ticks()
        if t_now-tank.t_ammo>3000:
            ammo_box.add(Ammo_Box(SIZE,num_box))
            t_now = 0
    
    for i in range(len(health_box), num_hbox[0]):
        t_now = pygame.time.get_ticks()
        if t_now-tank.t_ammo>6000:
            health_box.add(Health_Box(SIZE,num_hbox))
            t_now = 0
            
    #barrels
    dynamite.update(screen,tank)
    for d in dynamite:
        d.check_collide(missile_group)
    for i in range(len(dynamite), num_boom[0]):
        t_now = pygame.time.get_ticks()
        if t_now-tank.t_ammo>6000:
            dynamite.add(Barrel(SIZE,num_boom, explosions))
            t_now = 0

            
    for m in explosions:
        m.add(explosions)
        m.update(screen, tank)
    #trees spawning
    trees.update(screen, tank)
    for i in range(len(trees), num_trees[0]):
        trees.add(Tree(SIZE,num_trees))
    
    #HUD spawn
    screen.blit(hud_box,(420,0))
    screen.blit(hud_box2,(0,550))
    scoreboard = fun3.render(f'Kills: {tank.kills}', 1, (255,255,255))
    screen.blit(scoreboard, (430,10))
    
    ammo_count = fun3.render(f'Ammo: {tank.ammo}', 1, (255,255,255))
    screen.blit(ammo_count, (430,40))
    
    wave_warning = fun3.render('Round 1: Kill 10 enemies', 1, (255,255,255))
    screen.blit(wave_warning, (0,560))
          
    if tank.kills == 10:
        tank.kills = 0
        running = 0
    if len(players) == 0:
        t_nowk = pygame.time.get_ticks()
        t_k = 0
        if t_nowk-t_k>5000:
            running = 0
        
        
    #flip display
    pygame.display.flip()
    #get events
    events = pygame.event.get()
    #loop over our events to check for quit
    for e in events:
        tank.check_key()
        tank.check_mouse(e)
        #make the exit not break the code        
        if e.type == pygame.QUIT:
            print("さよなら！")
            running = 0
    clock.tick(60)
    fps = clock.get_fps()
    pygame.display.set_caption(f'{fps:01f}')
#music stop
pygame.mixer.music.stop()
pygame.mixer.music.unload()

#make bg
if tank.hb.health > 0:
    color = (50, 205, 75)
    title_surface = fun.render('YOU WIN!', 1, (255,255,255))
elif tank.hb.health <= 0:
    color = (200, 50, 100)
    title_surface = fun.render('YOU LOSE!', 1, (255,255,255))
end_bg = pygame.Surface(SIZE)
end_bg.fill(color)

###render the title (surface)
#title_surface = fun.render('YOU WIN!', 1, (255,255,255))
title_rect = title_surface.get_rect()
title_rect.center = (WIDTH/2, HEIGHT/2-50)

#END SCREEN LOOP #############################################################################################################################
running = 1
quit_flag = 0
while running:
    #blit the bg
    screen.blit(end_bg,(0,0))
    #blit the title to the screen
    screen.blit(title_surface, title_rect)
    pygame.display.flip()
    events = pygame.event.get()
    for e in events:
        if e.type == pygame.QUIT:
            running = 0
            quit_flag = 1
        if e.type == pygame.KEYDOWN:
            running = 0
        if e.type == pygame.MOUSEBUTTONDOWN:
            running = 0
    if tank.hb.health <= 0:
        pygame.time.wait(3000)
        pygame.quit()
        
#music switch it up
pygame.mixer.music.stop()
pygame.mixer.music.unload()

if quit_flag == 1:
    pygame.quit()

pygame.mixer.music.load(r"02. At Doom's Gate.mp3")
pygame.mixer.music.play(-1)
#get bg
bg = Background(SIZE,TS,tank)
bg.make_bg()
#HUD font
fun3 = pygame.font.SysFont(None, size=30)
#HUD box
hud_box = pygame.Surface((560, 100))
hud_box.fill((200,100,50))
hud_box2 = pygame.Surface((300, 50))
hud_box2.fill((200,100,50))


#MAIN GAME LOOP 2#########################################################################################################################
#make enemies
corporals = pygame.sprite.Group()
num_corporals = [3]

num_grunts = [10]
running = 1
quit_flag = 0
while running:
    screen.fill((49,87,44))
    bg.draw(screen)
    #blit the player
    for p in range(len(players), num_player[0]):
        players.add(tank)
    for p in players:    
        p.draw(screen)
        p.update()
        if p.check_collide(bad_missiles):
            p.hb.increment(-5)
    #blit the enemies
    grunts.update()
    for i in range(len(grunts), num_grunts[0]):
        t_now4 = pygame.time.get_ticks()
        if t_now4>5000:
            grunts.add(Enemy(SIZE, bad_missiles, num_grunts))
            t_now4 = 0
    for g in grunts:
        g.update()
        g.draw(screen, tank)
        if g.check_collide(missile_group):
            g.hb.increment(-5)
        elif g.check_collide(missile_group) and tank.money >= 15:
            g.hb.increment(-10)
        g.follow_player(tank.rect.centerx,tank.rect.centery)
        g.shoot()
        
    if len(grunts) < 10:
        t_nowk = pygame.time.get_ticks()
        t_k = 0
        if t_nowk-t_k>5000:
            tank.kills += 1
            tank.money += 1
            print(f'Kills: {tank.kills}')
            t_k = t_nowk
    #blit the enemies (BIGGER THREATS)
    corporals.update()
    for i in range(len(corporals), num_corporals[0]):
        t_now4 = pygame.time.get_ticks()
        if t_now4>5000:
            corporals.add(Big_Enemy(SIZE, bad_missiles, num_corporals))
            t_now4 = 0
    for g in corporals:
        g.update()
        g.draw(screen, tank)
        if g.check_collide(missile_group):
            g.hb.increment(-5)
        elif g.check_collide(missile_group) and tank.money >= 15:
            g.hb.increment(-10)
        g.follow_player(tank.rect.centerx,tank.rect.centery)
        g.shoot()
        
    if len(corporals) < 3:
        t_nowk = pygame.time.get_ticks()
        t_k = 0
        if t_nowk-t_k>5000:
            tank.kills += 1
            tank.money += 4
            print(f'Kills: {tank.kills}')
            t_k = t_nowk
            

    #draw missiles
    #update missiles
    for m in missile_group:
        m.add(missile_group)
        m.update()
        m.draw(screen)
        m.check_collide(grunts)
        m.check_collide(corporals)
        if m.x < 0 or m.x > WIDTH or m.y < 0 or m.y > HEIGHT:
            missile_group.remove(m)
    for b in bad_missiles:
        b.add(bad_missiles)
        b.update()
        b.draw2(screen, tank)
        b.check_collide(players)
        if b.x < 0 or b.x > WIDTH or b.y < 0 or b.y > HEIGHT:
            bad_missiles.remove(b)
            
    #make ammo boxes
    ammo_box.update(screen,tank)
    ammo_grab = pygame.sprite.spritecollide(tank, ammo_box,0)
    for g in ammo_grab:
        g.retrieve()
    for a in ammo_box:
        a.update(screen,tank)
            
    #make health boxes
    health_box.update(screen,tank)
    health_grab = pygame.sprite.spritecollide(tank, health_box,0)
    for h in health_grab:
        h.retrieve()
    for e in health_box:
        e.update(screen,tank)
            
        
    for i in range(len(ammo_box), num_box[0]):
        t_now = pygame.time.get_ticks()
        if t_now-tank.t_ammo>3000:
            ammo_box.add(Ammo_Box(SIZE,num_box))
            t_now = 0
    
    for i in range(len(health_box), num_hbox[0]):
        t_now = pygame.time.get_ticks()
        if t_now-tank.t_ammo>6000:
            health_box.add(Health_Box(SIZE,num_hbox))
            t_now = 0
    #barrels
    dynamite.update(screen,tank)
    for d in dynamite:
        d.check_collide(missile_group)
    for i in range(len(dynamite), num_boom[0]):
        t_now = pygame.time.get_ticks()
        if t_now-tank.t_ammo>6000:
            dynamite.add(Barrel(SIZE,num_boom, explosions))
            t_now = 0

            
    for m in explosions:
        m.add(explosions)
        m.update(screen, tank)
    #trees spawning
    trees.update(screen, tank)
    for i in range(len(trees), num_trees[0]):
        trees.add(Tree(SIZE,num_trees))
    
    #HUD spawn
    screen.blit(hud_box,(420,0))
    screen.blit(hud_box2,(0,550))
    scoreboard = fun3.render(f'Kills: {tank.kills}', 1, (255,255,255))
    screen.blit(scoreboard, (430,10))
    
    ammo_count = fun3.render(f'Ammo: {tank.ammo}', 1, (255,255,255))
    screen.blit(ammo_count, (430,40))
    wave_warning = fun3.render('Round 2: Kill 25 enemies', 1, (255,255,255))
    screen.blit(wave_warning, (0,560))  
    
    if tank.kills == 25:
        tank.kills = 0
        running = 0
    if len(players) == 0:
        t_nowk = pygame.time.get_ticks()
        t_k = 0
        if t_nowk-t_k>5000:
            running = 0
        
        
    #flip display
    pygame.display.flip()
    #get events
    events = pygame.event.get()
    #loop over our events to check for quit
    for e in events:
        tank.check_key()
        tank.check_mouse(e)
        #make the exit not break the code        
        if e.type == pygame.QUIT:
            print("さよなら！")
            running = 0
    clock.tick(60)
    fps = clock.get_fps()
    pygame.display.set_caption(f'{fps:01f}')
#music stop
pygame.mixer.music.stop()
pygame.mixer.music.unload()

#make bg
if tank.hb.health > 0:
    color = (50, 205, 75)
    title_surface = fun.render('YOU WIN!', 1, (255,255,255))
elif tank.hb.health <= 0:
    color = (200, 50, 100)
    title_surface = fun.render('YOU LOSE!', 1, (255,255,255))
end_bg2 = pygame.Surface(SIZE)
end_bg2.fill(color)

###render the title (surface)
#title_surface = fun.render('YOU WIN!', 1, (255,255,255))
title_rect = title_surface.get_rect()
title_rect.center = (WIDTH/2, HEIGHT/2-50)

#END SCREEN LOOP 2#############################################################################################################################
running = 1
quit_flag = 0
while running:
    #blit the bg
    screen.blit(end_bg2,(0,0))
    #blit the title to the screen
    screen.blit(title_surface, title_rect)
    pygame.display.flip()
    events = pygame.event.get()
    for e in events:
        if e.type == pygame.QUIT:
            running = 0
            quit_flag = 1
        if e.type == pygame.KEYDOWN:
            running = 0
        if e.type == pygame.MOUSEBUTTONDOWN:
            running = 0
    if tank.hb.health <= 0:
        pygame.time.wait(3000)
        pygame.quit()        
        
#music switch it up
pygame.mixer.music.stop()
pygame.mixer.music.unload()

if quit_flag == 1:
    pygame.quit()
    
    
pygame.mixer.music.load(r"02. At Doom's Gate.mp3")
pygame.mixer.music.play(-1)
#get bg
bg = Background(SIZE,TS,tank)
bg.make_bg()
#HUD font
fun3 = pygame.font.SysFont(None, size=30)
#HUD box
hud_box = pygame.Surface((560, 100))
hud_box.fill((200,100,50))
hud_box2 = pygame.Surface((300, 50))
hud_box2.fill((200,100,50))


#MAIN GAME LOOP 3#########################################################################################################################
#make enemies
corporals = pygame.sprite.Group()
num_corporals = [2]

captains = pygame.sprite.Group()
num_caps = [1]

num_grunts = [5]
running = 1
quit_flag = 0
while running:
    screen.fill((49,87,44))
    bg.draw(screen)
    #blit the player
    for p in range(len(players), num_player[0]):
        players.add(tank)
    for p in players:    
        p.draw(screen)
        p.update()
        if p.check_collide(bad_missiles):
            p.hb.increment(-2)
        if p.check_collide(bad_BMG):
            p.hb.increment(-7)
    #blit the enemies
    grunts.update()
    for i in range(len(grunts), num_grunts[0]):
        t_now4 = pygame.time.get_ticks()
        if t_now4>5000:
            grunts.add(Enemy(SIZE, bad_missiles, num_grunts))
            t_now4 = 0
    for g in grunts:
        g.update()
        g.draw(screen, tank)
        if g.check_collide(missile_group):
            g.hb.increment(-4)
        elif g.check_collide(missile_group) and tank.money >= 15:
            g.hb.increment(-6)
        g.follow_player(tank.rect.centerx,tank.rect.centery)
        g.shoot()
        
    if len(grunts) < 5:
        t_nowk = pygame.time.get_ticks()
        t_k = 0
        if t_nowk-t_k>5000:
            tank.kills += 1
            tank.money += 1
            print(f'Kills: {tank.kills}')
            t_k = t_nowk
    #blit the enemies (BIGGER THREATS)
    corporals.update()
    for i in range(len(corporals), num_corporals[0]):
        t_now4 = pygame.time.get_ticks()
        if t_now4>5000:
            corporals.add(Big_Enemy(SIZE, bad_missiles, num_corporals))
            t_now4 = 0
    for g in corporals:
        g.update()
        g.draw(screen, tank)
        if g.check_collide(missile_group):
            g.hb.increment(-2.5)
        elif g.check_collide(missile_group) and tank.money >= 15:
            g.hb.increment(-5)
        g.follow_player(tank.rect.centerx,tank.rect.centery)
        g.shoot()
        
    if len(corporals) < 2:
        t_nowk = pygame.time.get_ticks()
        t_k = 0
        if t_nowk-t_k>5000:
            tank.kills += 1
            tank.money += 4
            print(f'Kills: {tank.kills}')
            t_k = t_nowk
    #blit the enemies (BIGGEst THREATS)
    captains.update()
    for i in range(len(captains), num_caps[0]):
        t_now4 = pygame.time.get_ticks()
        if t_now4>5000:
            captains.add(Biggest_Enemy(SIZE, bad_BMG, num_caps))
            t_now4 = 0
    for g in captains:
        g.update()
        g.draw(screen, tank)
        if g.check_collide(missile_group):
            g.hb.increment(-1)
        elif g.check_collide(missile_group) and tank.money >= 15:
            g.hb.increment(-2)
        g.follow_player(tank.rect.centerx,tank.rect.centery)
        g.shoot()
        
    if len(captains) < 1:
        t_nowk = pygame.time.get_ticks()
        t_k = 0
        if t_nowk-t_k>5000:
            tank.kills += 1
            tank.money += 150
            print(f'Kills: {tank.kills}')
            t_k = t_nowk        

    #draw missiles
    #update missiles
    for m in missile_group:
        m.add(missile_group)
        m.update()
        m.draw(screen)
        m.check_collide(grunts)
        m.check_collide(corporals)
        m.check_collide(captains)
        if m.x < 0 or m.x > WIDTH or m.y < 0 or m.y > HEIGHT:
            missile_group.remove(m)
    for b in bad_missiles:
        b.add(bad_missiles)
        b.update()
        b.draw2(screen, tank)
        b.check_collide(players)
        if b.x < 0 or b.x > WIDTH or b.y < 0 or b.y > HEIGHT:
            bad_missiles.remove(b)
            
    for b in bad_BMG:
        b.add(bad_BMG)
        b.update()
        b.draw2(screen, tank)
        b.check_collide(players)
        if b.x < 0 or b.x > WIDTH or b.y < 0 or b.y > HEIGHT:
            bad_BMG.remove(b)
            
    #make ammo boxes
    ammo_box.update(screen,tank)
    ammo_grab = pygame.sprite.spritecollide(tank, ammo_box,0)
    for g in ammo_grab:
        g.retrieve()
    for a in ammo_box:
        a.update(screen,tank)
            
    #make health boxes
    health_box.update(screen,tank)
    health_grab = pygame.sprite.spritecollide(tank, health_box,0)
    for h in health_grab:
        h.retrieve()
    for e in health_box:
        e.update(screen,tank)
            
        
    for i in range(len(ammo_box), num_box[0]):
        t_now = pygame.time.get_ticks()
        if t_now-tank.t_ammo>3000:
            ammo_box.add(Ammo_Box(SIZE,num_box))
            t_now = 0
    
    for i in range(len(health_box), num_hbox[0]):
        t_now = pygame.time.get_ticks()
        if t_now-tank.t_ammo>6000:
            health_box.add(Health_Box(SIZE,num_hbox))
            t_now = 0
    #barrels
    dynamite.update(screen,tank)
    for d in dynamite:
        d.check_collide(missile_group)
    for i in range(len(dynamite), num_boom[0]):
        t_now = pygame.time.get_ticks()
        if t_now-tank.t_ammo>6000:
            dynamite.add(Barrel(SIZE,num_boom, explosions))
            t_now = 0

            
    for m in explosions:
        m.add(explosions)
        m.update(screen, tank)
    #trees spawning
    trees.update(screen, tank)
    for i in range(len(trees), num_trees[0]):
        trees.add(Tree(SIZE,num_trees))
    
    #HUD spawn
    screen.blit(hud_box,(420,0))
    screen.blit(hud_box2,(0,550))
    scoreboard = fun3.render(f'Kills: {tank.kills}', 1, (255,255,255))
    screen.blit(scoreboard, (430,10))
    
    ammo_count = fun3.render(f'Ammo: {tank.ammo}', 1, (255,255,255))
    screen.blit(ammo_count, (430,40))
    wave_warning = fun3.render('Round 3: Kill 100 enemies', 1, (255,255,255))
    screen.blit(wave_warning, (0,560))  
    
    if tank.kills == 100:
        tank.kills = 0
        running = 0
    if len(players) == 0:
        t_nowk = pygame.time.get_ticks()
        t_k = 0
        if t_nowk-t_k>5000:
            running = 0
        
        
    #flip display
    pygame.display.flip()
    #get events
    events = pygame.event.get()
    #loop over our events to check for quit
    for e in events:
        tank.check_key()
        tank.check_mouse(e)
        #make the exit not break the code        
        if e.type == pygame.QUIT:
            print("さよなら！")
            running = 0
    clock.tick(60)
    fps = clock.get_fps()
    pygame.display.set_caption(f'{fps:01f}')
#music stop
pygame.mixer.music.stop()
pygame.mixer.music.unload()

#make bg
if tank.hb.health > 0:
    color = (50, 205, 75)
    title_surface = fun.render('YOU WIN!', 1, (255,255,255))
elif tank.hb.health <= 0:
    color = (200, 50, 100)
    title_surface = fun.render('YOU LOSE!', 1, (255,255,255))
end_bg2 = pygame.Surface(SIZE)
end_bg2.fill(color)

###render the title (surface)
#title_surface = fun.render('YOU WIN!', 1, (255,255,255))
title_rect = title_surface.get_rect()
title_rect.center = (WIDTH/2, HEIGHT/2-50)

#END SCREEN LOOP 3#############################################################################################################################
running = 1
quit_flag = 0
while running:
    #blit the bg
    screen.blit(end_bg2,(0,0))
    #blit the title to the screen
    screen.blit(title_surface, title_rect)
    pygame.display.flip()
    events = pygame.event.get()
    for e in events:
        if e.type == pygame.QUIT:
            running = 0
            quit_flag = 1
        if e.type == pygame.KEYDOWN:
            running = 0
        if e.type == pygame.MOUSEBUTTONDOWN:
            running = 0
    if tank.hb.health <= 0:
        pygame.time.wait(3000)
        pygame.quit()        
        
#music switch it up
pygame.mixer.music.stop()
pygame.mixer.music.unload()

if quit_flag == 1:
    pygame.quit()
pygame.quit()
