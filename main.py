import pygame
from constants import *
from logger import log_state


def main():
	print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	print(f"Screen width: {SCREEN_WIDTH}")
	print(f"Screen height: {SCREEN_HEIGHT}")

	#initialize the game and draw a screen
	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

	#Create fps limiter
	clock = pygame.time.Clock()
	dt = 0.0

	#Creating the game loop
	while True:
		log_state()
		screen.fill("black")
		for event in pygame.event.get():

			#Quit function
			if event.type == pygame.QUIT:
				return

		pygame.display.flip()
		dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
