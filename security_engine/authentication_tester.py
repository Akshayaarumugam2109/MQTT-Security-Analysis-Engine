import paho.mqtt.client as mqtt
from alerts.alert_manager import generate_alert

BROKER = "localhost"
PORT = 1883

credentials = [
    ("admin", "admin"),
    ("test", "test"),
    ("user", "password")
]


def test_auth():

    print("\nTesting MQTT Authentication...\n")

    weak_credentials = []

    for username, password in credentials:

        client = mqtt.Client(client_id="auth_test")

        client.username_pw_set(username, password)

        try:

            client.connect(BROKER, PORT)

            weak_credentials.append((username, password))

            client.disconnect()

        except:
            pass

    if weak_credentials:

        print("Weak Credentials Found:")

        for u, p in weak_credentials:

            print(u, "/", p)

            generate_alert(
                "Weak Credentials Detected",
                u,
                "HIGH"
            )

    else:

        print("Authentication Secure")


if __name__ == "__main__":
    test_auth()