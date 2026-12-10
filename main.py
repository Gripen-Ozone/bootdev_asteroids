from os import kill

import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import *

from asteroids import *
from asteroidfield import *

from shot import *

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
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()

	# assign the Player and asteroid class to the updatable and drawable groups
	# MUST BE DONE BEFORE CREATING player_object so it assigns it correctly.
	Player.containers = (updatable, drawable)
	Asteroid.containers = (updatable, drawable, asteroids)
	AsteroidField.containers = (updatable)
	Shot.containers = (drawable, updatable, shots)

	# player object initialization and draw
	player_object = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, PLAYER_RADIUS)
	player_object.draw(screen)

	#NO LONGER NEEDED | SINCE THE ASTEROIDS ARE BEING SPAWNED AS PART OF THE ASTEROID FIELD WE DONT NEED AN EXTRA ONE ASTEROID
	# asteroid object initialization and draw
	#asteroid_object = Asteroid()
	#asteroid_object.draw(screen)

	#asteroid field object creations
	asteroid_field_object = AsteroidField()

	#Creating the game loop
	while True:
		log_state()
		for event in pygame.event.get():

			#Quit function
			if event.type == pygame.QUIT:
				return

		screen.fill("black")

		#update position of all objects in updateable
		for object in updatable:
			object.update(dt)

		# check collisions
		for rock in asteroids:
			if rock.collides_with(player_object):
				log_event("player_hit")
				print(f"Game over!")
				sys.exit()
			for shot in shots:
				if rock.collides_with(shot):
					rock.split()
					shot.kill()
					log_event("asteroid_shot")

		# drawable group object draw
		for object in drawable:
			object.draw(screen)
		
		#screen refresh and fps limiter
		dt = clock.tick(60) / 1000
		pygame.display.flip()
		

if __name__ == "__main__":
    main()
