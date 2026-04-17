import pygame
from circleshape import *
from constants import *
from logger import log_state
from player import *
from asteroidfield import *
from logger import *
import sys


def main():
    pygame.init()

    clock_object = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    player = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    asteroidfield = AsteroidField()

    shots = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        screen.fill("black")

        for ast in asteroids:
            if ast.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for aste in asteroids:
            for s in shots:
                if s.collides_with(aste):
                    log_event("asteroid_shot")
                    s.kill()
                    aste.split()

        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()
        dt = clock_object.tick(60) / 1000

    """print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
                print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")"""


if __name__ == "__main__":
    main()
