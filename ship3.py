import random
import math
import pygame
import sys

def creaAsteroides():
    # create list of asteroids
    global asteroids
    global nivel
    for i in range(10 + nivel * 3):
        # 0 type of asteroid (1 small, 2 medium, 3 large)
        # 1 x position
        # 2 y position
        # 3 angle
        # 4 x vel
        # 5 y vel
        # 6 angular vel
        asteroids.append(
            [random.randint(0, 2), random.randint(0, 1) * 1000 + 100, random.randint(0, height - 200) + 100,
             random.randint(0, int(2 * math.pi)), random.uniform(-0.5 - nivel * 0.05, 0.5 + nivel * 0.05),
             random.uniform(-0.5 - nivel * 0.05, 0.5 + nivel * 0.05),
             random.uniform(-0.05, 0.05)])


def subeNivel():
    global nivel
    global subeniveltimer
    global subiendonivel
    nivel = nivel +1
    print("Nivel: " , nivel)
    subeniveltimer = pygame.time.get_ticks()
    subiendonivel = True

def destroyAsteroidProcess(asteroidId):
    global asteroids
    global shots
    global asteroidBeingDestroyed
    asteroid = asteroids[asteroidId]
    asteroid_explosion_sound.play()  # Play the asteroid explosion sound effect
    # first disappear asteroid
    asteroids = [[typ, x, y, ang, xvel, yvel, angvel] for i, (typ, x, y, ang, xvel, yvel, angvel)
                 in enumerate(asteroids) if i != asteroidId]
    asteroidBeingDestroyed = -1
    # Add score based on asteroid size: large=1, medium=2, small=3 points
    # asteroid[0] mapping: 0=small, 1=medium, 2=large
    global score
    if asteroid[0] == 0:  # small
        score += 3
    elif asteroid[0] == 1:  # medium
        score += 2
    elif asteroid[0] == 2:  # large
        score += 1

    if asteroid[0] == 1: ## it's medium, create two small ones
        asteroids.append([0, asteroid[1], asteroid[2] , random.randint(0, int(2*math.pi)), random.uniform(-0.5 - nivel * 0.1,
        0.5 + nivel * 0.05), random.uniform(-0.5 - nivel * 0.05, 0.5 + nivel * 0.05) , random.uniform(-0.05, 0.05) ])
        asteroids.append([0, asteroid[1], asteroid[2], random.randint(0, int(2 * math.pi)), random.uniform(-0.5 - nivel * 0.05,
        0.5 + nivel * 0.05), random.uniform(-0.5 - nivel * 0.05, 0.5 + nivel * 0.05), random.uniform(-0.05, 0.05)])
    if asteroid[0] == 2: ## it's big, create two medium ones
        asteroids.append([1, asteroid[1], asteroid[2], random.randint(0, int(2 * math.pi)),
        random.uniform(-0.5 - nivel * 0.05, 0.5 + nivel * 0.05), random.uniform(-0.5 - nivel * 0.05, 0.5 + nivel * 0.05),
        random.uniform(-0.05, 0.05)])
        asteroids.append([1, asteroid[1], asteroid[2], random.randint(0, int(2 * math.pi)),
        random.uniform(-0.5 - nivel * 0.05, 0.5 + nivel * 0.05),
        random.uniform(-0.5 - nivel * 0.05, 0.5 + nivel * 0.05), random.uniform(-0.05, 0.05)])

# 0 type of asteroid (0 small, 1 medium, 2 large)
# 1 x position
# 2 y position
# 3 angle
# 4 x vel
# 5 y vel
# 6 angular vel

def shipLoseProcess():
    startExplosion()
    global noShipOnScreen, x_explode, y_explode, ang_explode
    global x, y, yvel, xvel, yvel, angulo
    global lives, current_state
    noShipOnScreen = True
    x_explode = x
    y_explode = y
    ang_explode = angulo
    x = 600
    y = 300
    yvel = 0
    xvel = 0
    angulo = 0
    shots.clear()
    global shipLosetimer
    shipLosetimer =  pygame.time.get_ticks()
    lives -= 1
    if lives <= 0:
        current_state = STATE_GAME_OVER

def startExplosion():
    global shipExplode
    shipExplode.clear()
    global shipExplodeSegmentAngles
    shipExplodeSegmentAngles.clear()
    for line in shipDraw:
        shipExplode.append([line[0], line[1], line[2], line[3], line[4]])
        x1 = line[1]
        y1 = line[2]
        d1, a1 = cartAPol(x1, y1)
        #a1 = a1 + random.uniform(-math.pi / 2, math.pi / 2)
        shipExplodeSegmentAngles.append(a1)

def shipTryAgainProcess():
    global noShipOnScreen
    noShipOnScreen = False

def cartAPol(x, y):
    dist = (x**2 + y**2)**0.5
    ang = math.atan2(y, x)
    return dist, ang

def polACart(dist, ang):
    x = math.cos(ang)*dist
    y = math.sin(ang)*dist
    return x, y

def giraPuntoEnAngulo(x, y, angulo):
    dist, ang = cartAPol(x, y)
    x, y = polACart(dist, ang+angulo)
    return x, y

def drawObject(p, x, y, angulo): # dibujar la nave con el angulo indicado
    global green, red, yellow, white
    for i in range(0, len(p)):
        color = red
        col, x1, y1, x2, y2 = p[i]
        x1, y1 = giraPuntoEnAngulo(x1, y1, angulo)
        x1 = x1 + x
        y1 = y1 + y
        x2, y2 = giraPuntoEnAngulo(x2, y2, angulo)
        x2 = x2 + x
        y2 = y2 + y
        if col == 1:
            color = green
        elif col == 2:
            color = red
        elif col == 4:
            color = yellow
        elif col == 5:
            color = white
        pygame.draw.line(screen, color, (x1, y1), (x2, y2), 2)

# Initialize Pygame
pygame.init()
# Set up display
width, height = 1200, 700
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Ship")

# Initialize the mixer for sound
pygame.mixer.init()

# Font and score
font = pygame.font.SysFont(None, 36)
score = 0
lives = 3

# Game states
STATE_START = 0
STATE_PLAYING = 1
STATE_GAME_OVER = 2
current_state = STATE_START

# Global game state used by helper functions
nivel = 1
asteroids = list()
asteroidBeingDestroyed = -1
shipExplode = list()
shipExplodeSegmentAngles = list()
x = 600
y = 300
yvel = 0
xvel = 0
angulo = 0
noShipOnScreen = False
shipLosetimer = pygame.time.get_ticks()
subeniveltimer = pygame.time.get_ticks()
x_explode = -1
y_explode = -1
ang_explode = -1
subiendonivel = False



# Load sound effect (make sure the file path is correct)
shoot_sound = pygame.mixer.Sound("laser-gun.wav")
explosion_sound = pygame.mixer.Sound("explosion.wav")
asteroid_explosion_sound = pygame.mixer.Sound("asteroidExplode.wav")

# Define colors
green = (0, 255, 255) # 1
red = (255, 0, 0) #     2
blue = (0, 0, 255) # 3
yellow = (255, 255, 0) # 4
black = (0, 0, 0)
white = (255, 255, 255) #5

shots = list()
shotsTmp = list()

shipDraw = [(1,0,-20, 5, -12) , (1, 5, -12, 5, -10) , (1, 5, -10, 10, -5), (1, 10, -5, 12,0),
            (1, 12, 0, 20,5), (1, 20,5, 22,10), (1, 22,10, 23, 15), (1, 23, 15, 7, 15),
            (1, 7, 15, 10, 20), (1, 10, 20, 5, 20), (1, -5, 20, -10, 20), (1, -10,20, -7, 15),
            (1, -7,15, -23,15), (1, -23,15, -22, 10,), (1, -22, 10, -20, 5), (1, -20, 5, -12, 0),
            (1, -12, 0, -10, -5), (1, -10, -5, -5, -10), (1, -5, -10, -5, -12),
            (1, -5, -12, 0, -20), (2, 0, -17, 3, -10), (2, 3, -10, 7, 15), (2, 7,15, 5,20), (2, 5,20, -5, 20),
            (2, -5, 20, -7, 15), (2, -7, 15, -3, -10), (2, -3, -10, 0, -17)]

thrustDraw = [(2, -2,20, -5, 22), (2, -5, 22, -5, 27), (2, -5, 27, 0, 45), (2, 0, 45, 5, 27), (2, 5,27, 5, 22),
              (2, 5,22, 2, 20), (4, 0,23,3,25), (4, 3,25,2,30), (4, 2,30, 0, 35), (4, 0, 35, -2,30), (4, -2, 30,-3,25),
              (4, -3,25, 0, 23)]

asteroidDraw = [(5, 3, -8, 3, -3), (5, 3, -3, 7, 0), (5, 7,0, 5, 5), (5, 5, 5, 3,5), (5, 3,5, 0, 8),
                (5, 0, 8, -3, 8), (5, -3, 8, -5, 3) , (5, -5, 3, -8, 3), (5, -8, 3, -8, -3), (5, -8, -3, -3, -8),
                (5, -3, -8, 3, -8)]

bigAsteroidDraw = [(5, 6, -16, 6, -6), (5, 6, -6, 14, 0), (5, 14,0, 10, 10), (5, 10, 10, 6,10), (5, 6,10, 0, 16),
                (5, 0, 16, -6, 16), (5, -6, 16, -10, 6) , (5, -10, 6, -16, 6), (5, -16, 6, -16, -6), (5, -16, -6, -6, -16),
                (5, -6, -16, 6, -16)]

biggerAsteroidDraw = [(5, 12, -32, 12, -12), (5, 12, -12, 28, 0), (5, 28,0, 20, 20), (5, 20, 20, 12,20), (5, 12, 20, 0, 32),
                (5, 0, 32, -12, 32), (5, -12, 32, -20, 12) , (5, -20, 12, -32, 12), (5, -32, 12, -32, -12), (5, -32, -12, -12, -32),
                (5, -12, -32, 12, -32)]

# Define a constant for starting lives



# Main loop

def main():
    global current_state, lives

    global shots, asteroids, asteroidBeingDestroyed, score, nivel,  x, y, noShipOnScreen, subiendonivel
    global xvel, yvel, angulo, shipLosetimer, subeniveltimer, shipExplodeSegmentAngles, shipExplode, x_explode, y_explode
    clock = pygame.time.Clock()
    running = True
    x = 600
    y = 300
    yvel = 0
    xvel = 0
    angulo = 0

    noShipOnScreen = False
    shipLosetimer = pygame.time.get_ticks()
    subeniveltimer = pygame.time.get_ticks()

    shipExplodeSegmentAngles = list()
    x_explode = -1
    y_explode = -1
    ang_explode = -1
    nivel = 1
    subiendonivel = False

    asteroids = list()
    creaAsteroides()

    asteroidBeingDestroyed = -1

    channel = pygame.mixer.find_channel()

    while running:
        if current_state == STATE_START:
            screen.fill(black)
            start_text = font.render("Press SPACE to start", True, white)
            screen.blit(start_text, (width//2 - 100, height//2))
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    current_state = STATE_PLAYING
                    # reset game variables
                    lives = 3
                    score = 0
                    nivel = 1
                    asteroids = []
                    creaAsteroides()
                    x = 600
                    y = 300
                    yvel = 0
                    xvel = 0
                    angulo = 0
                    noShipOnScreen = False
                    shots = []
        elif current_state == STATE_GAME_OVER:
            screen.fill(black)
            game_over_text = font.render("Game Over. Press R to restart", True, white)
            screen.blit(game_over_text, (width//2 - 150, height//2))
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    current_state = STATE_START
        else:  # STATE_PLAYING
            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT or y < -50:
                    pygame.quit()
                    sys.exit()
                if not noShipOnScreen and  event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:  # Detect the " " key press
                        shotx, shoty = giraPuntoEnAngulo(0, -22, angulo )
                        shots.append((shotx + x, shoty + y, angulo))
                        shoot_sound.play()  # Play the shooting sound effect

            if len(asteroids) == 0 and not subiendonivel:
                subeNivel()

            if subiendonivel:
                if subeniveltimer + 3000 < pygame.time.get_ticks() :
                    subiendonivel = False
                    creaAsteroides()

            if not noShipOnScreen:
                keys = pygame.key.get_pressed()
                if keys[pygame.K_LEFT]:
                    angulo = angulo - 0.04

                if keys[pygame.K_RIGHT]:
                    angulo = angulo + 0.04

                if keys[pygame.K_UP]:
                    dx, dy = polACart(0.04, angulo+ math.pi/2)
                    xvel = xvel - dx
                    yvel = yvel - dy

                y = y + yvel
                x = x + xvel

                if x > width + 20:
                    x = -19
                if x < -19:
                    x = width + 20
                if y > height + 20:
                    y = -19
                if y < -19:
                    y = height + 20

            # Clear the screen
            screen.fill(black)
            if not noShipOnScreen:
                drawObject(shipDraw, x, y, angulo)
                # dbujar el fuego de la nave
                if keys[pygame.K_UP]:
                    drawObject(thrustDraw, x, y, angulo)
            else:
                if pygame.time.get_ticks() < shipLosetimer + 1000:
                    drawObject(shipExplode, x_explode, y_explode, ang_explode)

            # Render score
            score_surf = font.render(f"Score: {score} Lives: {lives}", True, white)
            screen.blit(score_surf, (800, 660))
            # draw asteroids
            for i in range(len(asteroids)):
                asteroid = asteroids[i]
                if asteroid[0] == 0:
                    drawObject(asteroidDraw, asteroid[1], asteroid[2], asteroid[3])
                if asteroid[0] == 1:
                    drawObject(bigAsteroidDraw, asteroid[1], asteroid[2], asteroid[3])
                if asteroid[0] == 2:
                    drawObject(biggerAsteroidDraw, asteroid[1], asteroid[2], asteroid[3])

            #update asteroids position
            for i in range(len(asteroids)):
                asteroid = asteroids[i]
                asteroid[1] = asteroid[1] + asteroid[4]
                asteroid[2] = asteroid[2] + asteroid[5]
                asteroid[3] = asteroid[3] + asteroid[6]
                margin = 2 ** asteroid[0] * 8
                if asteroid[2] > height + margin:
                    asteroid[2] = - margin
                if asteroid[2] < -margin:
                    asteroid[2] = height + margin
                if asteroid[1] > width + margin:
                    asteroid[1] = - margin
                if asteroid[1] < -margin:
                    asteroid[1] = width + margin
                asteroids[i] = asteroid

            if not noShipOnScreen:
                # revisar que no haya una colisión con la nave
                for i in range(len(asteroids)):
                    asteroid = asteroids[i]
                    margin = 2 ** asteroid[0] * 8
                    dist = math.sqrt((asteroid[1] - x) **2 + (asteroid[2] - y)**2 )
                    if dist < margin + 23:
                        if not channel.get_busy():
                            channel.play(explosion_sound)  # Play the shooting sound effect
                            shipLoseProcess()

                # actualizar y mostrar las balas
                for i in range(len(shots)):
                    shotx, shoty, shotAng = shots[i]
                    dx, dy = polACart(5, shotAng - math.pi/2)
                    shotx = shotx + dx
                    shoty = shoty + dy
                    shots[i] = (shotx, shoty, shotAng)
                    pygame.draw.circle(screen, white, (shotx, shoty) , 2)

                # revisar si se destruye un asteroide
                for i in range(len(asteroids)):
                    for j in range(len(shots)):
                        asteroid = asteroids[i]
                        margin = 2 ** asteroid[0] * 8
                        shot = shots[j]
                        dist = math.sqrt((shot[0] - asteroid[1])**2 + (shot[1] - asteroid[2])**2)
                        if dist < margin and asteroidBeingDestroyed == -1:
                            asteroidBeingDestroyed = i
                if asteroidBeingDestroyed != -1:
                    shots = [(shotx, shoty, shotAng) for x, (shotx, shoty, shotAng) in enumerate(shots) if x != j]
                    destroyAsteroidProcess(asteroidBeingDestroyed)

                # eliminate shots that exit the screen (using list comprehension)
                shots = [(shotx, shoty, shotAng) for shotx, shoty, shotAng in shots if 0 < shotx < width and 0 < shoty < height]

            if noShipOnScreen:
                if pygame.time.get_ticks() > shipLosetimer  + 5000:
                    shipTryAgainProcess()
                else:  #  calcular los puntos de la explosion
                    if pygame.time.get_ticks() < shipLosetimer + 1000:
                        for i in range( len(shipExplode)):
                            line = shipExplode[i]
                            dx, dy = polACart(3, shipExplodeSegmentAngles[i])
                            line[1] = line[1] + dx
                            line[2] = line[2] + dy
                            line[3] = line[3] + dx
                            line[4] = line[4] + dy

        # Update the display
        pygame.display.flip()

        # Control the frame rate
        clock.tick(120)


if __name__ == '__main__':
    main()