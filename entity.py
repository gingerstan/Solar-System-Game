from pygame.sprite import Sprite, Group
from pygame.surface import Surface
import pygame as py
from event_bus import bus
import math
import json

py.init()

G = 6.67430e-11  # Gravitational constant
SCALE = 6e-11 
ZOOM_SCALE = 1e-9 

class Entity(Sprite):
	ALL_ENTS = Group()

	DT_OPTIONS = [0, 10000, 100000, 200000, 500000]
	DT_IND = 0
	DT = 10000

	def __init__(self,pos,vel,mass,color=(0,0,0),width=2,height=2,radius=0):
		super().__init__()
		Entity.ALL_ENTS.add(self)

		self.pos = pos
		self.vel = vel
		self.mass = mass
		self.color = color

		self.image = Surface((width,height)).convert_alpha()
		# self.image.fill(color)
		self.rect = self.image.get_rect()

		if radius:
			py.draw.circle(self.image,self.color,(radius/2,radius/2),radius/2)
			# self.image.fill((255,0,255))

	def update(self):
		fx = fy = 0
		for other in Entity.ALL_ENTS:
			if other != self:
				dx = other.pos[0] - self.pos[0]
				dy = other.pos[1] - self.pos[1]
				r = math.sqrt(dx*dx + dy*dy)
				if r > 10000:
					# Formula: F = G * (m1 * m2) / r^2
					f = G * self.mass * other.mass / (r*r)
					fx += f * dx / r
					fy += f * dy / r
		
		# Formula: a = F / m  (based on F = ma)
		ax = fx / self.mass
		ay = fy / self.mass

		self.vel[0] += ax * Entity.DT
		self.vel[1] += ay * Entity.DT
		self.pos[0] += self.vel[0] * Entity.DT
		self.pos[1] += self.vel[1] * Entity.DT

	def change_DT():
		if Entity.DT_IND < len(Entity.DT_OPTIONS) - 1:
			Entity.DT_IND += 1
		else:
			Entity.DT_IND = 0
		Entity.DT = Entity.DT_OPTIONS[Entity.DT_IND]

	def get_rect(self):	
		scale = 3e-11  
		return (int(self.pos[0] * scale),int(self.pos[1] * scale)) 

	def save_all(self):
		pass

bus.subscribe("space",Entity.change_DT)

