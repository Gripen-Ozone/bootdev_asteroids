import pygame
from constants import *
from logger import log_state
from player import *


def main():
	print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	print(f"Screen width: {SCREEN_WIDTH}")
	print(f"Screen height: {SCREEN_HEIGHT}")

	#initialize the game and draw a screen
	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	screen.fill("black")

	#Create fps limiter
	clock = pygame.time.Clock()
	dt = 0.0

	# Create groups for game objects
	updatable = Pygame.sprite.Group()
	drawable = Pygame.sprite.Group()

	# assign the Player class to the updatable and drawable groups
	# MUST BE DONE BEFORE CREATING player_object so it assigns it correctly.
	Player.containers = (updatable, drawable)

	# player object initialization
	player_object = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, PLAYER_RADIUS)

	# player object draw
	player_object.draw(screen)

	#Creating the game loop
	while True:
		log_state()
		for event in pygame.event.get():

			#Quit function
			if event.type == pygame.QUIT:
				return

		screen.fill("black")

		#update position of all objects in updateable
		updatable.update(dt)

		# drawable group object draw
		drawable.draw(screen)
		
		#screen refresh and fps limiter
		dt = clock.tick(60) / 1000
		pygame.display.flip()
		

if __name__ == "__main__":
    main()
