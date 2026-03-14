import time
from collections import defaultdict
from alerts.alert_manager import generate_alert
from intelligence.risk_engine import update_risk_score

message_count = defaultdict(int)
start_time = time.time()

THRESHOLD = 50


def detect_attack(device):

    global start_time

    message_count[device] += 1

    elapsed = time.time() - start_time

    if elapsed >= 1:

        rate = message_count[device]

        if rate > THRESHOLD:

            print("? MQTT Flood Attack Detected:", device)

            generate_alert(
                "MQTT Flood Attack",
                device,
                "HIGH"
            )

            update_risk_score(20)

        message_count[device] = 0
        start_time = time.time()