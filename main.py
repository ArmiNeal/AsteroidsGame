import os

os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'

import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
import logger 

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()
