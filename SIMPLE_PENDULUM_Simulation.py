import pygame
import math
#************************
WIDTH = 1400
HEIGHT = 700
Ceiling_Length = 200
g = 800
TITLE = "SIMPLE PENDULUM"
#************************
pygame.init()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()
running = True
#************************
class Pendulum:
    def __init__(self,extreme):
        self.y = extreme[1]
        self.x = extreme[0]
        self.ang_v = 0
        self.dist = ((self.y-100)**2 + (self.x-WIDTH//2)**2)**0.5
        self.theta = math.atan2((self.x-WIDTH//2),(100-self.y))
    def update(self):
        torque = -g * ((WIDTH//2-self.x)/self.dist)
        self.ang_v += (torque/self.dist)*(1/60)
        self.theta += self.ang_v*(1/60)
        self.x = WIDTH//2 + self.dist*math.sin(self.theta)
        self.y = 100 - self.dist*math.cos(self.theta)
    def draw(self):
        pygame.draw.line(screen,(225,225,225),(WIDTH//2,100),(self.x,self.y),2)
        pygame.draw.circle(screen,(0,225,0),(self.x,self.y),20)
#************************
pendulums = []
while running:
    screen.fill((0,0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx,my = pygame.mouse.get_pos()
            pendulums.append(Pendulum([mx,my]))
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                pendulums = []
    pygame.draw.line(screen,(225,0,0),(WIDTH//2 - Ceiling_Length//2,100),(WIDTH//2 + Ceiling_Length//2,100),5)
    for pendulum in pendulums:
        pendulum.update()
        pendulum.draw()
    pygame.display.update()
    clock.tick(60)
pygame.quit()