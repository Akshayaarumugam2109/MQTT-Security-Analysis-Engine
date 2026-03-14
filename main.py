import subprocess
import time

print("\n===== MQTT Security Monitoring System =====\n")

print("Starting MQTT Broker...")
subprocess.Popen(["python3", "broker/broker_manager.py"])

time.sleep(3)

print("Starting MQTT Monitor...")
subprocess.Popen(["python3", "-m", "security_engine.mqtt_monitor"])

time.sleep(2)

print("Starting IoT Device Simulators...")
subprocess.Popen(["python3", "iot_devices/camera_device.py"])
subprocess.Popen(["python3", "iot_devices/temperature_sensor.py"])

print("\nSystem started successfully.")
print("Open dashboard using:")
print("streamlit run dashboard/app.py")