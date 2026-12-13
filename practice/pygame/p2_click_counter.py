
import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Click Counter")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 72)

clicks = 0
positions = []

running = True

while running:

    # 1. EVENTS
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # TODO 1: Count mouse clicks
        if event.type == pygame.MOUSEBUTTONDOWN:
            clicks += 1
            positions.append(event.pos)

    # 2. DRAW
    screen.fill((30, 30, 46))

    # TODO 2: Display click count
    text = font.render(f"Clicks: {clicks}", True, (255, 255, 255))
    screen.blit(text, text.get_rect(center=(400, 300)))

    # TODO 3: Draw circles wherever clicked
    for x, y in positions:
        pygame.draw.circle(screen, (255, 200, 0), (x, y), 10)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
