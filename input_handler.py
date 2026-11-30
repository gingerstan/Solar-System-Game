import pygame as py, sys
from pygame.locals import QUIT
from event_bus import bus

class InputHandler:
	def __init__(self):
		self.keys = { chr(c+97) : False for c in range(26)}
		self.keys.update({
							"left" : False,
							"right" : False,
							"left_prev" : False,
							"right_prev" : False,
							"mouse_pos" : [0,0],
							"mouse_up" : False,
							"mouse_down" : False,
							"shift" : False,
							"shift_prev" : False,
							"space" : False,
							"space_prev" : False
						})

	def get_keys(self):
		keys = self.keys
		for event in py.event.get():
			if event.type == QUIT:
				py.quit()
				sys.exit()

			if event.type == py.KEYDOWN:
				if event.key == py.K_SPACE:
					keys["space"] = True
				if event.key == py.K_LSHIFT:
					keys["shift"] = True
		
			if event.type == py.KEYUP:
				if event.key == py.K_SPACE:
					keys["space"] = False
				if event.key == py.K_LSHIFT:
					keys["shift"] = False

			if event.type == py.KEYDOWN:
				if event.key == py.K_w:
					keys["w"] = True
				if event.key == py.K_a:
					keys["a"] = True
				if event.key == py.K_s:
					keys["s"] = True
				if event.key == py.K_d:
					keys["d"] = True

			if event.type == py.KEYUP:
				if event.key == py.K_w:
					keys["w"] = False
				if event.key == py.K_a:
					keys["a"] = False
				if event.key == py.K_s:
					keys["s"] = False
				if event.key == py.K_d:
					keys["d"] = False


			if event.type == py.MOUSEBUTTONDOWN:
				if py.mouse.get_pressed()[0]:
					keys["left_mouse"] = True
				if py.mouse.get_pressed()[2]:
					keys["right_mouse"] = True

			if event.type == py.MOUSEBUTTONUP:
				if not py.mouse.get_pressed()[0]:
					keys["left_mouse"] = False
				if not py.mouse.get_pressed()[2]:
					keys["right_mouse"] = False

			if event.type == py.MOUSEWHEEL:
				if event.y > 0:
					keys["mouse_up"] = True
				elif event.y < 0:
					keys["mouse_down"] = True
			else: 
				keys["mouse_up"] = False
				keys["mouse_down"] = False

		keys["mouse_pos"] = py.mouse.get_pos()

		if not keys["left"] and keys["left_prev"]:
			bus.call("left",keys["mouse_pos"])

		if not keys["right"] and keys["right_prev"]:
			bus.call("right", keys["mouse_pos"])

		if not keys["space"] and keys["space_prev"]:
			bus.call("space")

		if not keys["shift"] and keys["shift_prev"]:
			bus.call("shift")

	def left_click(self):
		return not self.keys["left"] and self.keys["left_prev"]

	def right_click(self):
		return not self.keys["right"] and self.keys["right_prev"]

	def space_bar_click(self):
		return not self.keys["space"] and self.keys["space_prev"]

	def shift_click(self):
		return not self.keys["shift"] and self.keys["shift_prev"]

	def update(self):
		self.keys["left_prev"] = self.keys["left"]
		self.keys["right_prev"] = self.keys["right"]
		self.keys["space_prev"] = self.keys["space"]
		self.keys["shift_prev"] = self.keys["shift"]