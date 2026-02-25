import pygame
from player import*

from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: 1280 \n"
    "Screen height: 720")

    pygame.init()

    #create an object of the "pygame.time.Clock" class
    clock = pygame.time.Clock() 
    dt=0

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    New_Player= Player(SCREEN_WIDTH/2,SCREEN_HEIGHT / 2)

#gameloop
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        
        New_Player.draw(screen)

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
