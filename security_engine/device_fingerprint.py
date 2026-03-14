import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PROFILE_DB = os.path.join(BASE_DIR, "database", "device_profiles.json")

device_profiles = {}


def learn_device(data):

    device = data["device_id"]
    topic = data["topic"]

    if device not in device_profiles:

        device_profiles[device] = {
            "topics": set(),
            "messages": 0
        }

    device_profiles[device]["topics"].add(topic)
    device_profiles[device]["messages"] += 1

    save_profiles()


def save_profiles():

    serializable = {}

    for d in device_profiles:

        serializable[d] = {
            "topics": list(device_profiles[d]["topics"]),
            "messages": device_profiles[d]["messages"]
        }

    with open(PROFILE_DB, "w") as f:

        json.dump(serializable, f, indent=4)