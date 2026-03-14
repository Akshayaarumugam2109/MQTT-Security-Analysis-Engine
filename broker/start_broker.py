from broker_manager import start_broker
from broker_status import check_broker


def main():

    print("\n===== Starting MQTT Infrastructure =====\n")

    start_broker()

    print("\nChecking broker status...\n")

    check_broker()


if __name__ == "__main__":
    main()