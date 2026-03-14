import paho.mqtt.client as mqtt
import time
import random

BROKER = "localhost"
PORT = 1883

devices = [
    ("home/light", "light_on"),
    ("home/light", "light_off"),
    ("home/door", "door_locked"),
    ("home/door", "door_unlocked"),
    ("home/motion", "motion_detected"),
]

client = mqtt.Client(client_id="device_simulator")

client.connect(BROKER, PORT)

print("\nIoT Device Simulator Running...\n")

while True:

    topic, message = random.choice(devices)

    client.publish(topic, message)

    print(f"Device Event -> {topic} : {message}")

    time.sleep(4)