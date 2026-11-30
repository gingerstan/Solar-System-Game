import pygame as py
import math as m
import logging
import time
from functools import partialmethod

from configs import (FRAMERATE, INIT_SCREEN_POS, SCREEN_RATIO,
					SCREEN_WIDTH, SCREEN_HEIGHT)
from camera import Camera
from event_bus import bus
from input_handler import InputHandler
from game_states import GameStates as GS
from load_assets import assets
from rock import Rock
from ship import Ship
from entity import Entity

class Game:
	g = None
	def __init__(self):
		Game.g = self
		
		self.screen = py.display.get_surface()
		self.clock = py.time.Clock()
		self.state = None
		self.IH = InputHandler()


	def main_loop(self):
		while True:
			self.main_menu()  # menu before game, choose duration
			self.game_loop()  # playing the game
			self.end_screen() # reset game object, show score

	def game_loop(self):
		self.state = GS.IN_GAME

		cam = Camera(self.IH.keys)
		cam.add(Entity.ALL_ENTS)

		while self.state is GS.IN_GAME:
			self.screen.fill((0,0,0))
			self.IH.get_keys()

			Entity.ALL_ENTS.update()

			if self.IH.shift_click():
				Entity.save_all()

			cam.draw()
						
			self.IH.update()
			py.display.update()
			dt = self.clock.tick(FRAMERATE) / 1000
			# object.x += FRAMERATE*dt


	def main_menu(self):	
		self.state = GS.START_MENU

	def end_screen(self):
		pass










if __name__ == "__main__":
	g = Game()
	g.main_loop()



# logging.basicConfig(
# 	level=logging.DEBUG,
# 	format="%(asctime)s - %(levelname)s - %(message)s",
# 	datefmt="%Y-%m-%d %H:%M",
# 	filename="debug.log",  # Omit to print to the console instead
# 	encoding="utf-8",
# )
# debug_logger = logging.getLogger(__name__)