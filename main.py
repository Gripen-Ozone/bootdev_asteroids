import pygame
from constants import *
from logger import log_state
import player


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

		#player object initialization
		player_object = Player(SCREEN_WIDTH/2 , SCREEN_HEIGHT/2, PLAYER_RADIUS)

		#player object draw
		player.draw(screen)

		#screen refresh and fps limiter
		pygame.display.flip()
		dt = clock.tick(60) / 1000




if __name__ == "__main__":
    main()
