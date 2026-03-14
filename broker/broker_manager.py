import subprocess
import os

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BROKER_CONFIG = os.path.join(BASE_DIR, "mosquitto.conf")


def start_broker():
    print("\nStarting MQTT Broker...\n")

    try:
        subprocess.Popen(["mosquitto", "-c", BROKER_CONFIG])
        print("MQTT Broker started successfully.")
    except Exception as e:
        print("Error starting broker:", e)


def stop_broker():
    print("\nStopping MQTT Broker...\n")

    try:
        os.system("pkill mosquitto")
        print("Broker stopped.")
    except Exception as e:
        print("Error stopping broker:", e)


def restart_broker():
    print("\nRestarting MQTT Broker...\n")

    stop_broker()
    start_broker()


if __name__ == "__main__":

    print("\n===== MQTT Broker Manager =====")

    print("1. Start Broker")
    print("2. Stop Broker")
    print("3. Restart Broker")

    choice = input("Select option: ")

    if choice == "1":
        start_broker()

    elif choice == "2":
        stop_broker()

    elif choice == "3":
        restart_broker()

    else:
        print("Invalid choice")