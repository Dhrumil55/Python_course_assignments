import random
print("rock")
print("paper")
print("sicessors")
player_wins = 0
computer_wins = 0
total_game = 3
while player_wins < total_game and computer_wins < total_game:
	player1 = input("enter your coice player1: ").lower()
	random_num = random.randint(0,2)
	if random_num == 0:
		computer_move = "rock"
	elif random_num == 1:
		computer_move = "paper"
	elif random_num == 2:
		computer_move = "sicessors"
	print(f"computer plays {computer_move}")
	print("SHOOT")
	if player1 == "rock" and computer_move == "paper":
		print("computer_move is winner.")
		computer_wins += 1
	elif player1 == "paper" and computer_move == "rock":
		print("player1 is winner")
		player_wins += 1
	elif player1 == "rock" and computer_move == "sicessors":
		print("player1 is winner")
		player_wins += 1
	elif player1 == "sicessors" and computer_move == "rock":
		print("computer_move is winner")
		computer_wins += 1
	elif player1 == "paper" and computer_move == "sicessors":
		print("computer_move is winner")
		computer_wins += 1
	elif player1 == "sicessors" and computer_move == "paper":
		print("player1 is winner")
		player_wins += 1
	elif player1 == computer_move:
		print("it's a tie")
	else:
		print("something went wrong")
	print(f"player won: {player_wins} and computer won: {computer_wins}")
if player_wins > computer_wins:
	print("conrats you won: ")
elif player_wins == computer_wins:
	print("its a tie")
else:
	print("computer won: ")