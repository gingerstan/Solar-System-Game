import json
from event_bus import bus
from entity import Entity
from pygame.sprite import Group

class Ship(Entity):
	ALL_SHIPS = Group()

	def __init__(self, name, pos, mass, radius, vel=[0,0], color=(0,0,0), thrust=[0,0]):
		super().__init__(pos,vel,mass,color=color,width=radius,height=radius,radius=radius)
		Ship.ALL_SHIPS.add(self)

		self.name = name
		self.radius = radius
		self.color = color
		self.acc = [0,0]
		self.f = [0,0]
		self.trail = []

	def update(self):
		super().update()

	def save_all():
		pass

	def launch_from(self):
		pass

	def land_on(self):
		pass 

ships = [
	Ship("Battleship",[9.701e12,-5e9],1e7,6,vel=[50,5000],color=(150,50,50))

]
