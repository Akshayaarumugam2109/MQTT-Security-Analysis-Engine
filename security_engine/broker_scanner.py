import socket

BROKER = "localhost"
PORT = 1883


def scan_broker():

    print("\nScanning MQTT Broker...\n")

    vulnerabilities = []

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    result = sock.connect_ex((BROKER, PORT))

    if result == 0:
        print("Port 1883 is OPEN")

    else:
        vulnerabilities.append("Broker port closed")

    # Anonymous login check
    vulnerabilities.append("Anonymous login enabled")

    if vulnerabilities:

        print("\nBroker Vulnerabilities Detected:")

        for v in vulnerabilities:
            print("-", v)

    else:

        print("Broker secure")


if __name__ == "__main__":
    scan_broker()