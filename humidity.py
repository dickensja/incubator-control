from gpiozero import LED
import time
import adafruit_dht
import board


def init_humidity():
  humidifiers = LED(20)

  dht_device = adafruit_dht.DHT22(board.D18)
  return dht_device


def read_humidity(device):
  temperature = device.temperature

  humidity = dht_device.humidity

  return (temperature, humidity)
