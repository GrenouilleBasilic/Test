import RPi.GPIO as GPIO
from signal import pause
import time 
import random 

GPIO.setmode(GPIO.BCM)
GPIO.setup(17, GPIO.OUT)
GPIO.setup(27, GPIO.OUT)

nombre_aleatoire = random.randint(1,3)
question = int(input("Trouve le nombre aléatoire entre 1 et 3"))

if question == nombre_aleatoire:
	print("Bravo")
	GPIO.output(27, GPIO.LOW)
	time.sleep(1)
	GPIO.output(27, GPIO.HIGH)

else:
	print("Perdu ! Le nombre était :", nombre_aleatoire)
	GPIO.output(17, GPIO.LOW)
	time.sleep(1)
	GPIO.output(17, GPIO.HIGH)
