from collections import defaultdict
import time

device_message_count = defaultdict(int)
device_last_seen = {}

def analyze_traffic(data):

    device = data["device_id"]

    device_message_count[device] += 1

    device_last_seen[device] = time.time()

    print(f"Device: {device} | Messages Sent: {device_message_count[device]}")