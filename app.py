import pygame, sys
import random

pygame.init()

pygame.mixer.init()
start = pygame.mixer.Sound('game_start.mp3')  # Or .mp3
hit = pygame.mixer.Sound('pong.ogg')
point = pygame.mixer.Sound('score.mp3')

start.play()


screen = pygame.display.set_mode((800,600))
clock = pygame.time.Clock()
pygame.display.set_caption('DS-GameDev')


score1 = 0
score2 = 0

font = pygame.font.Font(None, 64)

y1 = y2 = 250
width, height = 10, 100
paddle_speed = 275
ball_speed_x, ball_speed_y = random.randint(150, 300), random.randint(150, 300)


ball_radius = 10
ball_w = ball_h = ball_radius * 2 

ball = pygame.Rect(0, 0, ball_w, ball_h)
ball.center = (400, 300)

rect1 = pygame.Rect(800-width-10, y1, width, height)
rect2 = pygame.Rect(0+10, y2, width, height)



flag = True
while (flag): 
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            flag = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        y1 -= paddle_speed * dt
    if keys[pygame.K_DOWN]:
        y1 += paddle_speed * dt

    if keys[pygame.K_w]:
        y2 -= paddle_speed * dt
    if keys[pygame.K_s]:
        y2 += paddle_speed * dt

    ball.centerx += ball_speed_x * dt
    ball.centery += ball_speed_y * dt


    if ball.centery - ball_radius <= 0 or ball.centery + ball_radius >= 600:
        ball_speed_y = -ball_speed_y
    if ball.colliderect(rect1) or ball.colliderect(rect2):
        hit.play()
        ball_speed_x = -ball_speed_x
        ball_speed_y *= 1.05
        ball_speed_x *= 1.05
    if ball.left <= 0 or ball.right >= 800:
        if ball.left <= 0:
            score1 += 1
        elif ball.right >= 800:
            score2 += 1

        point.play()
        ball.x, ball.y = 375, 275
        ball_speed_x, ball_speed_y = random.randint(150, 300), random.randint(150, 300)
        
        pygame.time.delay(250)

    if y1 < 0:
        y1 = 0
    if y1 > 500:
        y1 = 500
    if y2 < 0:
        y2 = 0
    if y2 > 500:
        y2 = 500

    rect1.y = y1
    rect2.y = y2



    screen.fill((31,31,31))

    dash_height = 50   # height
    gap = 20           # space
    x = 800 // 2 - 2 # center line (2px thick)

    for y in range(0, 600, dash_height + gap):
        pygame.draw.rect(screen, (100,100,100), (x, y, 4, dash_height))

    pygame.draw.rect(screen, (188,188,188), rect1)
    pygame.draw.rect(screen, (188,188,188), rect2)
    pygame.draw.circle(screen, (255,255,255), (ball.x + ball_radius, ball.y + ball_radius), ball_radius)

    
    score1_surf = font.render(str(score1), True, (255,255,255))
    score2_surf = font.render(str(score2), True, (255,255,255))
    
    screen.blit(score2_surf, (800//4 - score2_surf.get_width()//2, 20))
    screen.blit(score1_surf, (3 * 800//4 - score1_surf.get_width()//2, 20))
    pygame.display.flip()


pygame.quit()
sys.exit()