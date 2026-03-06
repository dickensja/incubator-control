import time
import adafruit_dht
import board
import os
import sys
import glob

from datetime import datetime
from gpiozero import LED

import heat
import humidity
import oxygen


 



#############
# Main Loop #
#############

temp_sensors = init_temp()
heaters = init_heat()

while True:

  center_bottom_temp = read_temp(temp_sensors["center_bottom"])

  if center_bottom_temp < 25:
    print ("Cold! Turning on the heat.")
    heaters.on()
  else:
    print ("Warm now, that's enough.")
    heaters.off()

  print("Temp: " + str(center_bottom_temp))
  
  time.sleep(5)
	
#  for sensor, info in temp_sensors.items():
#    sensorfile = base_dir + info["id"] + "/temperature"
#    temp = read_temp(sensorfile)
#  
#    print(sensor + " registers a temperature of " + str(temp))

