import time
import json
import random
import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883
TOPIC = "home/mallampalli-abhiram-42110742-2025/sensor"

client = mqtt.Client()
client.connect(BROKER, PORT, 60)


DISCOVERY_PREFIX = "homeassistant"


client.publish(
    f"{DISCOVERY_PREFIX}/sensor/abhiram_temperature/config",
    json.dumps({
        "name": "Abhiram Temperature",
        "state_topic": TOPIC,
        "unit_of_measurement": "°C",
        "value_template": "{{ value_json.temperature }}"
    }),
    retain=True
)


client.publish(
    f"{DISCOVERY_PREFIX}/sensor/abhiram_humidity/config",
    json.dumps({
        "name": "Abhiram Humidity",
        "state_topic": TOPIC,
        "unit_of_measurement": "%",
        "value_template": "{{ value_json.humidity }}"
    }),
    retain=True
)


client.publish(
    f"{DISCOVERY_PREFIX}/sensor/abhiram_light/config",
    json.dumps({
        "name": "Abhiram Light Sensor",
        "state_topic": TOPIC,
        "unit_of_measurement": "lux",
        "value_template": "{{ value_json.extra_sensor.value }}"
    }),
    retain=True
)

print("MQTT auto-discovery messages sent.")


print("Now sending sensor values every 5 seconds...")

while True:
    payload = {
        "student_name": "Mallampalli Abhiram Madhav",
        "unique_id": "42110742",
        "temperature": round(random.uniform(21, 25), 2),
        "humidity": random.randint(40, 60),
        "extra_sensor": {
            "type": "light",
            "value": random.randint(100, 300)
        },
        "timestamp": int(time.time())
    }

    print("\nPublishing:", payload)
    client.publish(TOPIC, json.dumps(payload))
    time.sleep(5)
