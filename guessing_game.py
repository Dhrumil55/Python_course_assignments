import random
random_number = random.randint(1,10)
player = input("enter your guess from 1 to 10: ")
while player != random_number:
	if int(player) < random_number:
		print("your guess is too low")
		player = input("enter your guess again: ")
	elif int(player) > random_number:
		print("your guess is too high")
		player = input("enter your guess again: ")
	else:
		print("conrats, your guess is right :)")
		player = input("do yo want to play again? (y / n): ")
		if player == "y":
			random_number = random.randint(1,10)
			player = input("enter your guess from 1 to 10: ")
		else:
			break