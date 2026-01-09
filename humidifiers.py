from gpiozero import LED
from time import sleep
vent_fan = LED(20)

vent_fan.on()
sleep(120)
vent_fan.off()

