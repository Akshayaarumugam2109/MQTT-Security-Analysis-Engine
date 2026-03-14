import paho.mqtt.client as mqtt
import time
import random

BROKER = "localhost"
PORT = 1883
TOPIC = "home/temperature"

client = mqtt.Client(client_id="temperature_sensor")

client.connect(BROKER, PORT)

print("\nTemperature sensor started...\n")

while True:

    temperature = random.randint(20, 35)

    data = f"{temperature}C"

    client.publish(TOPIC, data)

    print("Temperature Sent:", data)

    time.sleep(5)