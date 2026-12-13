
import pygame

# Initialize pygame
pygame.init()

# Create the window
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bouncing Ball")

# Ball properties
x = 100
y = 100
radius = 20

speed_x = 5
speed_y = 5

# Your own modification: purple ball
ball_color = (160, 50, 220)

# Clock
clock = pygame.time.Clock()

running = True

while running:

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move the ball
    x += speed_x
    y += speed_y

    # Bounce off left and right walls
    if x + radius >= WIDTH or x - radius <= 0:
        speed_x = -speed_x

    # Bounce off top and bottom walls
    if y + radius >= HEIGHT or y - radius <= 0:
        speed_y = -speed_y

    # Draw background
    screen.fill((255, 255, 255))

    # Draw ball
    pygame.draw.circle(screen, ball_color, (x, y), radius)

    # Update display
    pygame.display.flip()

    clock.tick(60)

pygame.quit()
