city = input("enter where you live ")
if city == "los angeles" or city == "east bay":
	print("yo live in claifornia")
else:
	print("you live somewhere else")

age = input("enter your age ")
if int(age) > 13 and int(age) < 19:
	print("you are a teenage")
elif int(age) >= 20 and int(age) <= 50:
	print("you are an adult")
else:
	print("your time has come")

age2 = input("enter your age for movie ticket")
#2-8 child pay 2 dollars
#65 or plus elders pay 5 dollars
#pay 10 dollars

if not ((int(age2) >=2 and int(age2) <= 8) or int(age2) >=65):
	print("pay 10 dollars")
else:
	print("you are child or elder")