import requests
import os

BASE_URL = 'https://api.textbee.dev/api/v1'
SMS_KEY = os.getenv("SMS_KEY")
SMS_ID = os.getenv("SMS_ID")

response = requests.post(
  f'{BASE_URL}/gateway/devices/{SMS_ID}/send-sms',
  json={
    'recipients': ['+12705709875'],
    'message': "Beep boop, this is Joe's incubator control module, testing text functionality"
  },
  headers={'x-api-key': SMS_KEY}
)

print(response.json())
