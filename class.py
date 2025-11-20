class User:
	def __init__(self,first,last,age):
		self.first = first
		self.last = last
		self.age = age

	def full_name(self):
		return f"{self.first} {self.last}"

	def initials(self):
		return f"{self.first[0]}.{self.last[0]}."
	def likes(self, thing):
		return f"{self.first} likes {thing}"
	def is_senior(self):
		return self.age >= 65
	def birthday(self):
		self.age += 1
		return f"Happy {self.age}th birthday, {self.first}"

user1 = User("dhrumil", "shah", 26)
user2 = User("kajal", "shrivastava", 27)
user3 = User("parth", "patel", 28)

print(user1.full_name())
print(user2.initials())
print(user3.likes("daaarrruuuu"))
print(user1.is_senior())
print(user2.birthday())