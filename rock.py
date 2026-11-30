import json
from event_bus import bus
from entity import Entity
from pygame.sprite import Group

G = 6.67430e-11  # Gravitational constant
SCALE = 6e-11 
ZOOM_SCALE = 1e-9 

class Rock(Entity):
	ALL_ROCKS = Group()

	def __init__(self, name, pos, mass, radius, vel, color):
		super().__init__(pos,vel,mass,color=color,width=radius,height=radius,radius=radius)
		Rock.ALL_ROCKS.add(self)
		
		self.name = name
		self.color = color
		self.trail = []

	def update(self):
		super().update()

	def save_all():
		DICT = {}
		for rock in Rock.ALL_ROCKS:
			DICT[rock.name] = {
				"pos" : rock.pos,
				"vel" : rock.vel,
				"mass" : rock.mass,
				"radius" : rock.radius,
				"color" : rock.color
			}

		with open("save_data/all_rocks.json","w",encoding='utf-8') as file:
			json.dump(DICT,file,indent=4)

	def from_dict(self):
		pass


bodies = [
	Rock("Sun", [0,0], 2.3e31, 18, [0,0], (255, 255, 0)),  
	Rock("Mercury", [7.3e11,0], 3.3e23, 6, [0,47360], (169, 169, 169)), 
	Rock("Venus", [1.35e12,0], 4.9e24, 9, [0,35000], (255,165,0)),
	Rock("Earth",[1.86e12,0], 6e24, 10, [0,29780], (0,100,255)),
	Rock("Mars",[2.9e12,0], 6.4e23, 7, [0,24000], (255,100,0)),
	Rock("Jupiter",[9.7e12,0], 1.9e27, 16, [0,13000], (200,150,100)),
	Rock("Saturn",[1.8e13,0], 5.7e26, 15, [0,9700], (250,200,100)),
	Rock("Uranus",[3.6e13,0], 8.7e25, 14, [0,6800], (100,200,255)),
	Rock("Neptune",[5.6e13,0], 1e26, 12, [0,5400], (0,40,255)),
	Rock("Pluto",[9.7e13,0], 1.3e22, 4, [0,4700], (150,100,50))
]

