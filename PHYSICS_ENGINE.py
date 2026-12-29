import pygame
import math
import random
#---------------------------------
WIDTH = 1200
HEIGHT = 600 
TITLE = "PROJECTILE"
#---------------------------------
pygame.init()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("PROJECTILE")
clock = pygame.time.Clock()
class Ball:
    def __init__(self,x,y,vx,vy):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
    def update(self):
        self.vy += 1
        self.x += self.vx
        self.y += self.vy
        if self.y+10>=HEIGHT:
            self.y = HEIGHT-10
            self.vy = -0.95*self.vy
        if self.y-10<=0:
            self.y = 10
            self.vy = -0.95*self.vy
        if self.x+10>=WIDTH:
            self.x = WIDTH-10
            self.vx = -0.95*self.vx
        if self.x-10<=0:
            self.x = 10
            self.vx = -0.95*self.vx
    def draw(self):
        pygame.draw.circle(screen,(255,255,255),(int(self.x),int(self.y)),10)
class Line:
    def __init__(self,x1,y1,x2,y2):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
    def draw(self):
        pygame.draw.line(screen,(225,0,0),(self.x1,self.y1),(self.x2,self.y2),2)
balls = []
lines = []
st_pos = None
running = True 
while running:
    screen.fill((0,0,0))
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                mx,my = pygame.mouse.get_pos()
                balls.append(Ball(mx,my,random.uniform(-5,5),random.uniform(-2.5,2.5)))
            if event.button == 3:
                if st_pos == None:
                    mx,my = pygame.mouse.get_pos()
                    st_pos = (mx,my)
                else:
                    mx,my = pygame.mouse.get_pos()
                    lines.append(Line(st_pos[0],st_pos[1],mx,my))
                    st_pos = None
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                balls = []
                lines = []
            if event.key == pygame.K_r:
                if balls:
                    balls.pop()
        if event.type == pygame.QUIT:
            running = False
    for ball in balls:
        ball.update()
        for line in lines:
            x1,y1 = line.x1,line.y1
            x2,y2 = line.x2,line.y2
            dx = x2-x1
            dy = y2-y1
            px = ball.x - x1
            py = ball.y - y1
            line_len = dx*dx + dy*dy
            if line_len == 0:
                continue
            t = (px*dx + py*dy) / line_len
            closest_x = x1 + t*dx
            closest_y = y1 + t*dy
            dist_x = closest_x - ball.x
            dist_y = closest_y - ball.y
            dist = math.sqrt((dist_x)**2 + (dist_y)**2)
            if dist<=10 and dist!=0:
                nx = dist_x/dist
                ny = dist_y/dist
                dot = nx*ball.vx + ny*ball.vy
                ball.vx -= 2*dot*nx
                ball.vy -= 2*dot*ny
                overlap = 10 - dist
                ball.x += overlap*nx
                ball.y += overlap*ny
        ball.draw()
    for line in lines:
        line.draw()
    pygame.display.update()
    clock.tick(60)
pygame.quit()
    