import time
import adafruit_dht
import board
import os
import sys
import glob
from datetime import datetime


base_dir = '/sys/bus/w1/devices/w1_bus_master1/'

#map sensor serials to location
temp_sensors = {
  "stageright_top" : {
    "id"   : "28-0000007b9f0a",
    "temp" : None
  },
  "stageright_bottom" : {
    "id"   : "28-000000b4cd2a",
    "temp" : None
  },
  "center_top" : {
    "id"   : "28-00000097d57b",
    "temp" : None
  },
  "center_bottom" : {
    "id"   : "28-000000b1dc1a",
    "temp" : None
  },
  "stageleft_top" : {
    "id"   : "28-000000788da5",
    "temp" : None
  },
  "stageleft_bottom" : {
    "id"   : "28-011452e370aa",
    "temp" : None
  }
}

def read_temp(file):
  try:
    f = open(file, 'r')
    rawtemp = int(f.readline().strip())
    f.close()
    c_temp = round(rawtemp/1000,1)
    return c_temp
  except:
    return "Sensor Error"



#############
# Main Loop #
#############

while True:
	
  for sensor, info in temp_sensors.items():
    sensorfile = base_dir + info["id"] + "/temperature"
    temp = read_temp(sensorfile)
  
    print(sensor + " registers a temperature of " + str(temp))

  time.sleep(10)
