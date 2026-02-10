import turtle
import random

t = turtle.Turtle()
t.speed(15)

nombre_aleatoire = random.randint(1,3)
question = int(input("Trouve le nombre aléatoire entre 1 et 3"))
if question == nombre_aleatoire:
	print("Bravo")
	t.circle(25)
else:
	print("PErdu ! Le nombre était :", nombre_aleatoire)
	

