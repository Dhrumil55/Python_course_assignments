import requests
import pyfiglet
import termcolor
import random

msg = "DAD JOKES 3000"
ascii_art = pyfiglet.figlet_format(msg, font="slant")
text = termcolor.colored(ascii_art, color = "magenta")

print(text)
url = "https://icanhazdadjoke.com/search"
word = str(input("on which word you want joke: "))
#set_limit = int(input("how many jokes you want: "))

response = requests.get(
	url,
	headers= {"accept": "application/json"},
	params= {"term": word}

)

data = response.json()

cont = len(data["results"])
if cont != 0:
	rand  = random.choice(data["results"])
	print(f"Here are {cont} results for {word}, Here is one of them: {rand["joke"]}")
else:
	print("no jokes available for this word try again.")
