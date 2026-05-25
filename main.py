import pygame
import sys
import time

pygame.init()

print("Level: 1")

deaths = 0
player1_x = 100
player1_y = 600

size = (1400, 800)
screen = pygame.display.set_mode(size)

pygame.display.set_caption("Maze Game")
clock = pygame.time.Clock()

# START LEVEL
level = 1

level_size = 80

# PLAYERS
player1 = pygame.Rect(player1_x, player1_y, level_size, level_size)
player2 = pygame.Rect(player1_x, player1_y, 40, 40)

X_change = 0
Y_change = 0

# PLAYER SWITCHING
if level <= 7:
    player1_active = True
    player2_active = False
else:
    player1_active = False
    player2_active = True

# ---------------- LEVEL OBSTACLES ---------------- #

obstacles_l1 = [
    pygame.Rect(0, 750, 1400, 100),
    pygame.Rect(0, 0, 50, 1400),
    pygame.Rect(1350, 0, 50, 1400),
    pygame.Rect(0, 0, 1150, 50),
    pygame.Rect(0, 500, 1150, 50),
    pygame.Rect(250, 250, 1150, 50)
]

obstacles_l2 = [
    pygame.Rect(0, 750, 1400, 100),
    pygame.Rect(0, 0, 50, 1400),
    pygame.Rect(1350, 0, 50, 1400),
    pygame.Rect(0, 0, 1150, 50),
    pygame.Rect(200, 200, 50, 1000),
    pygame.Rect(500, 0, 50, 500),
    pygame.Rect(800, 200, 50, 1000),
    pygame.Rect(1100, 0, 50, 500),
]

obstacles_l3 = [
    pygame.Rect(0, 750, 1400, 100),
    pygame.Rect(0, 0, 50, 1400),
    pygame.Rect(1350, 0, 50, 1400),
    pygame.Rect(0, 0, 1150, 50),
    pygame.Rect(300, 400, 50, 1150),
    pygame.Rect(600, 250, 500, 50),
    pygame.Rect(600, 250, 50, 300),
    pygame.Rect(1100, 0, 50, 300),
    pygame.Rect(600, 500, 550, 50)
]

obstacles_l4 = [
    pygame.Rect(0, 750, 1400, 100),
    pygame.Rect(0, 0, 50, 1400),
    pygame.Rect(1350, 0, 50, 1400),
    pygame.Rect(0, 0, 1150, 50),
    pygame.Rect(0, 400, 200, 50),
    pygame.Rect(200, 200, 50, 250),
    pygame.Rect(600, 500, 1000, 50),
    pygame.Rect(600, 0, 50, 375),
    pygame.Rect(800, 300, 6000, 50)
]

obstacles_l5 = [
    pygame.Rect(0, 750, 1400, 100),
    pygame.Rect(0, 0, 50, 1400),
    pygame.Rect(1350, 0, 50, 1400),
    pygame.Rect(250, 0, 1150, 50),
    pygame.Rect(0, 300, 1000, 50),
    pygame.Rect(250, 550, 50, 250),
    pygame.Rect(500, 300, 50, 250),
    pygame.Rect(750, 550, 50, 250),
    pygame.Rect(1000, 300, 50, 250)
]

obstacles_l6 = [
    pygame.Rect(0, 750, 1400, 100),
    pygame.Rect(0, 0, 50, 1400),
    pygame.Rect(1350, 0, 50, 1400),
    pygame.Rect(0, 0, 1150, 50),
    pygame.Rect(250, 0, 50, 400),
    pygame.Rect(250, 525, 50, 1000),
    pygame.Rect(500, 0, 50, 200),
    pygame.Rect(500, 325, 50, 1000),
    pygame.Rect(750, 0, 50, 600),
    pygame.Rect(750, 725, 50, 100),
    pygame.Rect(1000, 0, 50, 100),
    pygame.Rect(1000, 225, 50, 1000)
]

obstacles_l7 = [
    pygame.Rect(0, 750, 1400, 100),
    pygame.Rect(0, 0, 50, 1400),
    pygame.Rect(1350, 0, 50, 1400),
    pygame.Rect(0, 0, 1150, 50),
    pygame.Rect(300, 400, 1150, 50),
    pygame.Rect(500, 150, 50, 150),
    pygame.Rect(750, 0, 50, 150),
    pygame.Rect(750, 300, 50, 100),
]

obstacles_l8 = [
   pygame.Rect(0, 775, 1400, 100),
   pygame.Rect(0, 0, 25, 1400),
   pygame.Rect(1375, 0, 50, 1400),
   pygame.Rect(0, 0, 1150, 25),
   pygame.Rect(150, 25, 25, 650),
   pygame.Rect(150, 650, 100, 25),
   pygame.Rect(325, 650, 200, 25),
   pygame.Rect(325, 500, 25, 150),
   pygame.Rect(500, 650, 25, 150),
   pygame.Rect(225, 500, 25, 150),
   pygame.Rect(150, 400, 200, 25),
   pygame.Rect(500, 100, 25, 475),
   pygame.Rect(600, 650, 325, 25),
   pygame.Rect(925, 650, 25, 200),
   pygame.Rect(500, 100, 100, 25),
   pygame.Rect(700, 25, 25, 175),
   pygame.Rect(700, 300, 25, 375),
   pygame.Rect(500, 575, 200, 25),
   pygame.Rect(300, 250, 200, 25),
   pygame.Rect(600, 300, 100, 25),
   pygame.Rect(1125, 0, 25, 675)
]


obstacles_l9 = [
   pygame.Rect(0, 775, 1400, 100),
   pygame.Rect(0, 0, 25, 1400),
   pygame.Rect(1375, 0, 50, 1400),
   pygame.Rect(0, 0, 1150, 25),
   pygame.Rect(150, 100, 25, 575),
   pygame.Rect(150, 100, 100, 25),
   pygame.Rect(150, 675, 100, 25),
   pygame.Rect(350, 550, 25, 500),
   pygame.Rect(150, 550, 200, 25),
   pygame.Rect(350, 200, 200, 25),
   pygame.Rect(525, 0, 25, 200),
   pygame.Rect(350, 300, 300, 25),
   pygame.Rect(350, 325, 25, 150),
   pygame.Rect(450, 400, 25, 600),
   pygame.Rect(450, 400, 200, 25),
   pygame.Rect(750, 400, 200, 25),
   pygame.Rect(625, 0, 25, 225),
   pygame.Rect(625, 300, 200, 25),
   pygame.Rect(800, 0, 25, 325),
   pygame.Rect(925, 0, 25, 675),
   pygame.Rect(925, 675, 300, 25),
   pygame.Rect(1200, 200, 25, 400),
   pygame.Rect(1200, 200, 400, 25)
]


obstacles_l10 = [
   pygame.Rect(0, 775, 1400, 100),
   pygame.Rect(0, 0, 25, 1400),
   pygame.Rect(1375, 0, 50, 1400),
   pygame.Rect(0, 0, 1320, 25),
]


obstacles_l11 = [
pygame.Rect(0, 775, 1400, 100),
   pygame.Rect(0, 0, 25, 1400),
   pygame.Rect(1375, 0, 50, 1400),
   pygame.Rect(0, 0, 1150, 25),
   pygame.Rect(100, 100, 25, 150),
   pygame.Rect(100, 100, 10000, 25),
   pygame.Rect(0, 350, 525, 25),
   pygame.Rect(175, 450, 350, 25),
   pygame.Rect(500, 375, 25, 100),
   pygame.Rect(175, 450, 25, 225),
   pygame.Rect(175, 650, 800, 25),
   pygame.Rect(1075, 650, 800, 25),
   pygame.Rect(275, 550, 800, 25),
   pygame.Rect(1175, 200, 25, 475),
   pygame.Rect(1075, 275, 25, 300),
   pygame.Rect(100, 250, 1000, 25),
   pygame.Rect(400, 450, 500, 25),
   pygame.Rect(400, 350, 500, 25)
]


# ---------------- LEVEL 12 ---------------- #

obstacles_l12 = [

   pygame.Rect(0, 775, 1400, 100),
   pygame.Rect(0, 0, 25, 1400),
   pygame.Rect(1375, 0, 50, 1400),
   pygame.Rect(0, 0, 1150, 25),
   pygame.Rect(0, 300, 200, 150),
   pygame.Rect(300, 200, 25, 400),
   pygame.Rect(300, 600, 200, 25),
   pygame.Rect(500, 200, 25, 425),
   pygame.Rect(150, 200, 150, 25),
   pygame.Rect(125, 0, 25, 225),
   pygame.Rect(625, 600, 1200, 25),
   pygame.Rect(1125, 10, 25, 150),
   pygame.Rect(1125, 160, 400, 25),
   pygame.Rect(625, 400, 6000, 25),
]

# ---------------- TELEPORTER ---------------- #

# x, y, width, height
teleporter_l12 = pygame.Rect(390, 500, 40, 40)

# TELEPORT DESTINATION
teleport_x = 1200
teleport_y = 100
teleporter_spawn = pygame.Rect(1200, 100, 40, 40)

# ---------------- DRAW FUNCTION ---------------- #

def draw_level(player, obstacles, obstacle_color):

    pygame.draw.rect(screen, (0, 255, 0), player)

    for obstacle in obstacles:
        pygame.draw.rect(screen, obstacle_color, obstacle)

# ---------------- MAIN LOOP ---------------- #

while True:

    screen.fill((33, 33, 33))

    # PLAYER SWITCHING

    if level <= 7:
        player1_active = True
        player2_active = False
    else:
        player1_active = False
        player2_active = True

    # DRAW LEVELS

    levels = {
        1: obstacles_l1,
        2: obstacles_l2,
        3: obstacles_l3,
        4: obstacles_l4,
        5: obstacles_l5,
        6: obstacles_l6,
        7: obstacles_l7,
        8: obstacles_l8,
        9: obstacles_l9,
        10: obstacles_l10,
        11: obstacles_l11,
        12: obstacles_l12
    }

    current_obstacles = levels[level]

    if level <= 7:
        draw_level(player1, current_obstacles, (155, 0, 0))
    else:
        draw_level(player2, current_obstacles, (0, 0, 255))

    # DRAW TELEPORTER ONLY IN LEVEL 12

    if level == 12:
        pygame.draw.rect(screen, (128, 0, 128), teleporter_l12)
        pygame.draw.rect(screen, (0, 100, 0), teleporter_spawn)

    pygame.display.update()

    # EVENTS

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            print(f"Level: {level}")
            print(f"Deaths: {deaths}")

            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_a:
                X_change = -4

            if event.key == pygame.K_d:
                X_change = 4

            if event.key == pygame.K_w:
                Y_change = -4

            if event.key == pygame.K_s:
                Y_change = 4

        if event.type == pygame.KEYUP:

            if event.key == pygame.K_a or event.key == pygame.K_d:
                X_change = 0

            if event.key == pygame.K_w or event.key == pygame.K_s:
                Y_change = 0

    # MOVEMENT

    if player1_active:
        player1.x += X_change
        player1.y += Y_change

    if player2_active:
        player2.x += X_change
        player2.y += Y_change

    current_player = player1 if player1_active else player2

    # COLLISION

    for obstacle in current_obstacles:

        if current_player.colliderect(obstacle):

            deaths += 1

            pygame.time.delay(500)

            current_player.x = 100
            current_player.y = 600

            break

    # ---------------- TELEPORTER COLLISION ---------------- #

    if level == 12:

        if player2.colliderect(teleporter_l12):
            time.sleep(0.25)
            player2.x = teleport_x
            player2.y = teleport_y

    # LEVEL COMPLETE

    if current_player.y <= 0:

        level += 1

        print(f"Level: {level} you've died {deaths} times to get there.")

        if level > 12:
            print("YOU WIN!")
            pygame.quit()
            sys.exit()

        player1.x = 100
        player1.y = 600

        player2.x = 100
        player2.y = 600
#a
    clock.tick(120)