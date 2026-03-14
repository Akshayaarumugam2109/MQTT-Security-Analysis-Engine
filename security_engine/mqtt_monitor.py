import paho.mqtt.client as mqtt
from datetime import datetime

# Security modules
from security_engine.topic_analyzer import analyze_topic
from security_engine.attack_detector import detect_attack
from security_engine.device_fingerprint import learn_device

# Database
from database.db_manager import insert_message



#extra
import sqlite3
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_FILE = os.path.join(BASE_DIR, "database", "security_monitor.db")

def log_attack(attack_type, device):

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO attacks (attack_type, device, timestamp)
        VALUES (?, ?, ?)
    """, (
        attack_type,
        device,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()






BROKER = "localhost"
PORT = 1883


def on_connect(client, userdata, flags, rc):
    print("\nMQTT Monitor Connected to Broker\n")
    client.subscribe("#")
    print("Monitoring all MQTT topics...\n")


def on_message(client, userdata, msg):
    topic = msg.topic
    payload = msg.payload.decode()

    device = topic.split("/")[-1]
    detect_attack(device)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    device_id = topic.split("/")[0]

    traffic_data = {
        "device_id": device_id,
        "topic": topic,
        "payload": payload,
        "timestamp": timestamp
    }

    print("Traffic:", traffic_data)

    # -------- STORE MESSAGE IN DATABASE --------
    insert_message(topic, device_id, payload)

    # -------- SECURITY ANALYSIS --------
    analyze_topic(traffic_data)
    detect_attack(device_id)
    learn_device(traffic_data)


client = mqtt.Client(client_id="mqtt_monitor")

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT)

client.loop_forever()