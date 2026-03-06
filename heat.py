import time
import adafruit_dht
import board
import os
import sys
import glob

from datetime import datetime
from gpiozero import LED

def init_temp():
  base_dir = '/sys/bus/w1/devices/w1_bus_master1/'
  
  #map sensor serials to location
  temp_sensors = {
    "stageright_top"    : base_dir + "28-0000007b9f0a/temperature",
    "stageright_bottom" : base_dir + "28-000000b4cd2a/temperature",
    "center_top"        : base_dir + "28-00000097d57b/temperature",
    "center_bottom"     : base_dir + "28-000000b1dc1a/temperature",
    "stageleft_top"     : base_dir + "28-000000788da5/temperature",
    "stageleft_bottom"  : base_dir + "28-011452e370aa/temperature",
  }
  return temp_sensors

def init_heat():
  heaters = LED(21)
  return heaters

def read_temp(file):
  try:
    f = open(file, 'r')
    rawtemp = int(f.readline().strip())
    f.close()
    c_temp = round(rawtemp/1000,1)
    return c_temp
  except:
    return "Sensor Error"
