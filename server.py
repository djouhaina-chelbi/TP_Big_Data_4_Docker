import paho.mqtt.client as mqtt

broker = "mqtt"
topic = "iot/temperature"

def on_message(client, userdata, message):
    print("Received:", str(message.payload.decode("utf-8")))

client = mqtt.Client()
client.on_message = on_message

client.connect(broker, 1883, 60)

client.subscribe(topic)

print("Server started... waiting data")

client.loop_forever()