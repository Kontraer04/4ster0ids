import pygame
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT

from logger import log_state


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: 1280 \n"
    "Screen height: 720")

    pygame.init()
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    while True:
        log_state()
        for event in pygame.event.get():
            pass
        screen.fill("black")
        pygame.display.flip
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return




#This line ensures that the main function is called only when this file is run
#directly; it won't run if it's imported as a module. It's considered 
# the "Pythonic" way to structure an executable program in Python.

if __name__ == "__main__":
    main()
