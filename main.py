import sys
import pygame
import player
import asteroid
import shot
from asteroidfield import AsteroidField

from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state
from logger import log_event

import circleshape

def main():
    #startup
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: 1280 \n" "Screen height: 720")

    pygame.init()

    # create an object of the "pygame.time.Clock" class
    clock = pygame.time.Clock() 
    dt=0

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    #               GROUPS
    updatable =pygame.sprite.Group()
    # group that will hold all the objects that can be updated
    drawable = pygame.sprite.Group()
    # group that will hold all the objects that can be drawn
    asteroids = pygame.sprite.Group()
    # group that holds all asteroids
    shots = pygame.sprite.Group()

    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (asteroids,updatable,drawable)
    AsteroidField.containers = (updatable,)
    shot.Shot.containers = (shots,updatable,drawable)
    # Add the Player class to the updatable and drawable
    # groups before the player object instance is created.


    New_Player = player.Player(SCREEN_WIDTH/2,SCREEN_HEIGHT / 2)
    New_AsteroidField = AsteroidField()
#gameloop
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        
        #New_Player.draw(screen)
        #New_Player.update(dt)
        updatable.update(dt)

        for thing in asteroids:
            if thing.collides_with(New_Player)==True:
                log_event("player_hit")
                print ("Game Over!")
                sys.exit()
            
            for bullet in shots:
                if thing.collides_with(bullet)==True:
                    log_event("asteroid_shot")
                    pygame.sprite.Sprite.kill(thing)
                    pygame.sprite.Sprite.kill(bullet)
        


        for thing in drawable:
            thing.draw(screen)

        pygame.display.flip()  

        #FPS = 60
        #converts the delta time from milliseconds to seconds
        dt=clock.tick(60)/1000 
        #print (dt)
        



#This line ensures that the main function is called only when this file is run
#directly; it won't run if it's imported as a module. It's considered 
# the "Pythonic" way to structure an executable program in Python.

if __name__ == "__main__":
    main()
