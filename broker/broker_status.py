import socket


def check_broker(host="localhost", port=1883):

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    result = sock.connect_ex((host, port))

    if result == 0:
        print("MQTT Broker is RUNNING")
        return True
    else:
        print("MQTT Broker is NOT running")
        return False


if __name__ == "__main__":
    check_broker()