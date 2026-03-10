import pygame
import random
from worldGen import World

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
pygame.display.set_caption('Verge')

world = World()

running = False
if __name__ == '__main__':
    running = True

    time = 0    

    while running:
        for events in pygame.event.get():
            if events.type == pygame.QUIT:
                running = False

        time += 1        

        screen.fill((0, 0, 0))
        world.draw(screen)
        world.draw_water(screen, time)
        world.createDetails(screen)
        world.createFlowers(screen)
        world.creatRocks(screen)
        world.createTrees(screen, time)
        

        pygame.display.flip()
        clock.tick(60)
