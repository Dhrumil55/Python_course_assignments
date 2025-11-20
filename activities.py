from random import choice
def eat(food,is_healthy):
	if not isinstance(is_healthy, bool):
		raise ValueError("is_healthy should be a boolean")
	ending = "because yolo"
	if is_healthy:
		ending="because my body is a temple"
	return f"i am eating {food}, {ending}"
def nap(num_hours):
	if num_hours >= 2:
		return f"i slept for {num_hours} hours ughh"
	return f"i feel refreshed"
def is_funny(person):
	if person is "tim":
		return False
	return True
def laugh():
	return choice(("hi","heheh","ohoho"))