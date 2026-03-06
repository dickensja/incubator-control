from gpiozero import LED
from time import sleep
heaters = LED(21)

heaters.on()
sleep(120)
heaters.off()

