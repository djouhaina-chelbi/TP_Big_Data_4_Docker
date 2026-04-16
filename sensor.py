import paho.mqtt.client as mqtt
import time
import random

broker = "mqtt"   
topic = "iot/temperature"

client = mqtt.Client()
client.connect(broker, 1883, 60)

while True:
    temp = random.randint(20, 40)
    message = f"{temp}"

    client.publish(topic, message)
    print("Sent:", message)

    time.sleep(2)