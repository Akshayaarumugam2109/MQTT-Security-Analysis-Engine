from alerts.alert_manager import generate_alert

allowed_topics = {
    "home": [
        "home/camera",
        "home/temperature"
    ]
}


def analyze_topic(data):

    device = data["device_id"]
    topic = data["topic"]

    if device in allowed_topics:

        if topic not in allowed_topics[device]:

            print("? Topic Hijacking Detected:", topic)

            generate_alert(
                "Unauthorized Topic Access",
                device,
                "MEDIUM"
            )

            return True

    return False