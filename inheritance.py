class animal:
	def __init__(self,name,species):
		self.name = name
		self.species = species
	def __repr__(self):
		return f"{self.name} is a {self.species}"
	def make_sound(self, sound):
		return f"this animal says {self.sound}"
class cat(animal):
	def __init__(self,name,breed,toy):
		super().__init__(name,species="cat")
		self.breed = breed
		self.toy = toy

	def play(self):
		return f"{self.name} plays with {self.toy}"

blue = cat("a","b","c")
print(blue.play())