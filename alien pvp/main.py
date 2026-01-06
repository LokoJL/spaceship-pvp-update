import pygame
import os

pygame.font.init()
pygame.mixer.init()
WIDTH, HEIGHT=900,500

WIN=pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Alien pvp")

spaceship_WIDTH, spaceship_HEIGHT=55, 60
v=2
yellow_shipimage=pygame.image.load(os.path.join("/Users/apple/Desktop/python 2/alien pvp/images/yellow_ship.png"))
yellow_ship=pygame.transform.rotate(pygame.transform.scale(yellow_shipimage,(spaceship_WIDTH,spaceship_HEIGHT)),90)
red_ship_image=pygame.image.load(os.path.join("/Users/apple/Desktop/python 2/alien pvp/images/red_ship.png"))
red_ship=pygame.transform.rotate(pygame.transform.scale(red_ship_image,(spaceship_WIDTH,spaceship_HEIGHT)),270)
space=pygame.image.load(os.path.join("/Users/apple/Desktop/python 2/alien pvp/images/space.png"))

BLACK=(0,0,0)
border=pygame.Rect(WIDTH/2,0,10, HEIGHT)
RED=(255,0,0)

fps=60
bullet_v=7
yellow_hit=pygame.USEREVENT+1
red_hit=pygame.USEREVENT+2

max_bullets=20



health_FONT=pygame.font.SysFont("ComicSans",40)
win_FONT=pygame.font.SysFont("Arial",60)

def draw_window(yellow,red,yellow_health,red_health,RED,red_bullet,yellow_bullet):
    WIN.blit(space,(0,0))
    WIN.blit(yellow_ship,(yellow.x,yellow.y))
    WIN.blit(red_ship,(red.x,red.y))
    yellow_health_text=health_FONT.render("Health:  "+str(yellow_health),True,(0,255,255))
    red_health_text=health_FONT.render("Health:  "+str(red_health),True,RED)

    WIN.blit(red_health_text,(WIDTH-red_health_text.get_width(),10))
    WIN.blit(yellow_health_text,(10,10))
    pygame.draw.rect(WIN,BLACK,border)

    for bullet in red_bullet:
        pygame.draw.rect(WIN,(0,255,255),bullet)
    for bullet in yellow_bullet:
        pygame.draw.rect(WIN,(255,0,0),bullet)


    pygame.display.update()

def yellow_move(keys_pressed,yellow):
    keys_pressed=pygame.key.get_pressed()
    if keys_pressed[pygame.K_a] and yellow.x-v>0:
        yellow.x-=v
    if keys_pressed[pygame.K_d] and yellow.x+v+yellow.width<border.x:
        yellow.x+=v
    if keys_pressed[pygame.K_w] and yellow.y-v>0:
        yellow.y-=v
    if keys_pressed[pygame.K_s] and yellow.y+v+yellow.height<HEIGHT:
        yellow.y+=v

def red_move(keys_pressed,red):
    keys_pressed=pygame.key.get_pressed()
    if keys_pressed[pygame.K_LEFT] and red.x-v>border.x:
        red.x-=v
    if keys_pressed[pygame.K_RIGHT] and red.x+v+red.width<WIDTH:
        red.x+=v
    if keys_pressed[pygame.K_UP] and red.y-v>0:
        red.y-=v
    if keys_pressed[pygame.K_DOWN] and red.y+v+red.height<HEIGHT:
        red.y+=v




def main():
    red = pygame.Rect(700,230,spaceship_WIDTH,spaceship_HEIGHT)
    yellow = pygame.Rect(100,230,spaceship_WIDTH,spaceship_WIDTH)
    run=True

    red_health=10
    yellow_health=10
    clock=pygame.time.Clock()
    yellow_bullet=[]
    red_bullet=[]

    while run:
        clock.tick(fps)
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                run=False

            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_LSHIFT and len(yellow_bullet)<max_bullets:
                    bullet=pygame.Rect(yellow.x+yellow.width,yellow.y+yellow.height//2-2,10,5)
                    yellow_bullet.append(bullet)
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_RSHIFT and len(red_bullet)<max_bullets:
                    bullet=pygame.Rect(red.x,red.y+red.height//2-2,10,5)
                    red_bullet.append(bullet)


        keys_pressed=pygame.key.get_pressed()
        yellow_move(keys_pressed,yellow)
        red_move(keys_pressed,red)
        draw_window(yellow,red,yellow_health,red_health,RED,yellow_bullet,red_bullet)

    pygame.quit()



if __name__=="__main__":
    main()