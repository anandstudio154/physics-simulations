import pygame
import math
#************************
WIDTH = 1300
HEIGHT = 600
TITLE = "Simple Harmonic Motion"
angular_freq = 5
#************************
pygame.init()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()
running = True
#************************
class Particle:
    def __init__(self,mean,extreme):
        self.t = 0
        self.xmean = mean[0]
        self.ymean = mean[1]
        self.x = extreme[0]
        self.y = extreme[1]
        self.xamplitude = -1*(mean[0]-extreme[0])
        self.yamplitude = -1*(mean[1]-extreme[1])
    def update(self):   
        self.t += 1/60
        self.x = self.xmean + self.xamplitude * math.cos(angular_freq*self.t)
        self.y = self.ymean + self.yamplitude * math.cos(angular_freq*self.t)
    def draw(self):
        pygame.draw.circle(screen,(0,225,225),(self.x,self.y),20)
#************************
balls = []
condition = False
while running:
    screen.fill((0,0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type==pygame.MOUSEBUTTONDOWN:
            if condition==False:
                initial = list(pygame.mouse.get_pos())
                condition = not condition
            else:
                final = list(pygame.mouse.get_pos())
                balls.append(Particle(initial,final))
                condition = not condition
        if event.type == pygame.KEYDOWN:
            if event.key==pygame.K_c:
                balls = []
    for ball in balls:
        ball.update()
        ball.draw()
    pygame.display.update()
    clock.tick(60)
pygame.quit()