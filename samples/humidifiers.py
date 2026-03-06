from gpiozero import LED
from time import sleep
humidifiers = LED(20)

humidifiers.on()
sleep(120)
vent_fan.off()

