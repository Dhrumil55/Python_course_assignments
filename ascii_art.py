import pyfiglet
import termcolor

word = str(input("what msg do you want to print: "))
word_color = str(input("what color: "))
ascii_art = pyfiglet.figlet_format(word, font="slant")
text = termcolor.colored(ascii_art, color = word_color)

print(text)


