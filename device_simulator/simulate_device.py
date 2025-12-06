import paho.mqtt.client as mqtt
import json
import time
import random

BROKER = "localhost"
PORT = 1883

client = mqtt.Client()
client.connect(BROKER, PORT, 60)

base_temp = 75.0
base_pressure = 101.3
base_vibration = 0.5

print("ESP32 simulator started. Publishing sensor data...")

try:
    while True:
        temp = base_temp + random.uniform(-2, 2)
        pressure = base_pressure + random.uniform(-0.5, 0.5)
        vibration = base_vibration + random.uniform(-0.1, 0.1)
        
        client.publish("plant/temp", json.dumps({"value": round(temp, 2)}))
        client.publish("plant/pressure", json.dumps({"value": round(pressure, 2)}))
        client.publish("plant/vibration", json.dumps({"value": round(vibration, 3)}))
        
        print(f"Published: Temp={temp:.2f}°C, Pressure={pressure:.2f}kPa, Vibration={vibration:.3f}g")
        time.sleep(1)
        
except KeyboardInterrupt:
    print("\nStopping simulator...")
    client.disconnect()
