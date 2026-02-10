import RPi.GPIO as GPIO
import time
import random 

GPIO.setmode(GPIO.BCM)
GPIO.setup(17, GPIO.OUT)

nombre = random.randint(1,3)
question = int(input("Trouve le nombre entre 1 et 3"))
if question == nombre:
	GPIO.ouput(17, GPIO.HIGH)
	time.sleep(5)
	GPIO.cleanup()
else: 
	print("Perdu !")
