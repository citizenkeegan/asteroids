import pygame
import sys
from player import *
from constants import *
from asteroid import *
from asteroidfield import *
from shot import *


def main():
    pygame.init()

    pygame.time.Clock
    dt = 0


    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots_group = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots_group, updatable, drawable)

    black = (0,0,0)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()


    clock = pygame.time.Clock()



    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        ms = clock.tick(60)
        dt = ms / 1000.0
        screen.fill(black)
        updatable.update(dt)
        for i in drawable:
            i.draw(screen)
        for i in asteroids:
            if i.collision(player):
                print ("Game over!")
                sys.exit()
        for i in asteroids:
            for s in shots_group:
                if s.collision(i):
                    i.split()
                    s.kill()

        pygame.display.flip()




if __name__ == "__main__":
    main()
