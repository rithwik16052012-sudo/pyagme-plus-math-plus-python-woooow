import math
import random
import pygame

pygame.init()
screen = pygame.display.set_mode((800, 500))
pygame.display.set_caption("Add more Sprites")

# Fallback colors in case image files are missing
BG_COLOR = (20, 20, 40)
PLAYER_COLOR = (0, 191, 255)
ENEMY_COLOR = (255, 69, 0)

font = pygame.font.Font("freesansbold.ttf", 32)

# Player
playerX = 370
playerY = 380
playerX_change = 0
playerY_change = 0
score = 0

# Reduced movement speed for the player (blue block)
PLAYER_SPEED = 3

# Enemies (7 sprites, random positions)
num_of_enemies = 7
enemyX = []
enemyY = []
for i in range(num_of_enemies):
    enemyX.append(random.randint(0, 736))
    enemyY.append(random.randint(50, 400))


def isCollision(x1, y1, x2, y2):
    distance = math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)
    return distance < 40


running = True
while running:
    # Fill screen with background color
    screen.fill(BG_COLOR)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -PLAYER_SPEED
            if event.key == pygame.K_RIGHT:
                playerX_change = PLAYER_SPEED
            if event.key == pygame.K_UP:
                playerY_change = -PLAYER_SPEED
            if event.key == pygame.K_DOWN:
                playerY_change = PLAYER_SPEED
        if event.type == pygame.KEYUP:
            playerX_change = 0
            playerY_change = 0

    playerX += playerX_change
    playerY += playerY_change
    playerX = max(0, min(playerX, 736))
    playerY = max(0, min(playerY, 436))

    for i in range(num_of_enemies):
        if isCollision(playerX, playerY, enemyX[i], enemyY[i]):
            score += 1
            enemyX[i] = random.randint(0, 736)
            enemyY[i] = random.randint(50, 400)
        # Draw enemy rectangle
        pygame.draw.rect(screen, ENEMY_COLOR, (enemyX[i], enemyY[i], 64, 64))

    # Draw player rectangle
    pygame.draw.rect(screen, PLAYER_COLOR, (playerX, playerY, 64, 64))

    screen.blit(
        font.render("Score : " + str(score), True, (255, 255, 255)),
        (10, 10),
    )
    pygame.display.update()

pygame.quit()