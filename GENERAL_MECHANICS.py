import pygame
#**********************
WIDTH = 1300
HEIGHT = 600
TITLE = "GENERAL MECHANICS"
gravity = 0
wind = 0
clock = pygame.time.Clock()
#**********************
pygame.init()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption(TITLE)
running = True
#**********************
class Particle:
    def __init__(self):
        self.x,self.y = pygame.mouse.get_pos()
        self.vx = 0
        self.vy = 0
        self.forcex = 0
        self.forcey = 0
        self.radius = 20
    def update(self):
        self.vx += (self.forcex+wind)*(1/60)
        self.vy += (self.forcey+gravity)*(1/60)
        self.x += self.vx*(1/60)
        self.y += self.vy*(1/60)
        if self.y>=HEIGHT:
            self.vy = -0.8*self.vy
            self.y = HEIGHT - self.radius
        if self.y<=0:
            self.vy = -1*self.vy
            self.y = self.radius
        if self.x>=WIDTH:
            self.vx = -1*self.vx
            self.x = WIDTH-self.radius
        if self.x<=0:
            self.vx = -1*self.vx
            self.x = self.radius
        
    def draw(self):
        pygame.draw.circle(screen,(0,225,225),(self.x,self.y),self.radius)
        pygame.draw.line(screen,(225,0,0),(self.x,self.y),(self.x+self.forcex/10,self.y+self.forcey/10))
#**********************
particles = []
condition = False
stopped = True
#**********************
def dist(lst1,lst2):
    return ((lst1[0]-lst2[0])**2 + (lst1[1]-lst2[1])**2)**0.5
#**********************
while running:
    screen.fill((0,0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                particles.append(Particle())
            if event.key == pygame.K_g:
                if gravity>0: gravity = 0
                else: gravity = 800
            if event.key == pygame.K_s:
                stopped = not stopped
            if event.key == pygame.K_RIGHT:
                wind += 50
            elif event.key == pygame.K_LEFT:
                wind -= 50
        if event.type == pygame.MOUSEBUTTONDOWN:
            if condition==False:
                mx1,my1 = pygame.mouse.get_pos()
                condition = True
            else:
                mx2,my2 = pygame.mouse.get_pos()
                for particle in particles:
                    if dist([particle.x,particle.y],[mx1,my1])<=particle.radius:
                        particle.forcex += (mx2-mx1)*10
                        particle.forcey += (my2-my1)*10
                condition = False
    if not stopped:
        for particle in particles[:]:
            particle.update()
            if particle.x>WIDTH or particle.x<0:
                particles.remove(particle)
            elif particle.y>HEIGHT or particle.y<0:
                particles.remove(particle)
    for particle in particles:
        particle.draw()
    clock.tick(60)
    pygame.display.update()
pygame.quit()