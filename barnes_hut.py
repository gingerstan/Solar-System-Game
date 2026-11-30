import math as m
import pygame as py

py.init()
screen = py.display.set_mode((1000,1000),0,32)
display.set_caption("barnes-hut")
clock = py.time.clock()

class Quadtree:
	def __init__(self,width,height):
		self.nodes = []
		self.WIDTH = width
		self.HEIGHT = height


	def insert(element):
		pass

	def insert_list(elements):
		pass




	class Node:
		def __init__(self, quad):
			self.children = []
			self.quad = quad

	class Quad:
		def __init__(self,center,size):
			self.center = center
			self.size = size

		def into_quad(self,corner):
			self.size *= 0.5
			self.center.pos[0] += (0.5 - corner and True) * self.size
			self.center.pos[1] += (0.5 - )


while True:
	screen.fill((0,0,0))
	for event in py.event.get():
		if event.type == QUIT:
			py.quit()
			sys.exit()


	py.display.update()
	clock.tick(100)





