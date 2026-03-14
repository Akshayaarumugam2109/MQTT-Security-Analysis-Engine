import paho.mqtt.client as mqtt
import time
import random

BROKER = "localhost"
PORT = 1883
TOPIC = "home/camera"

camera_events = [
    "motion_detected",
    "no_motion",
    "camera_online",
    "camera_offline"
]

client = mqtt.Client(client_id="camera_device")

client.connect(BROKER, PORT)

print("\nCamera device started...\n")

while True:

    event = random.choice(camera_events)

    client.publish(TOPIC, event)

    print("Camera Event Sent:", event)

    time.sleep(3)