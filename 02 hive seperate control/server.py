import network
import time
import machine
from umqtt import MQTTClient

# ==========================
# Wi-Fi
# ==========================
SSID = "iot kids"
PASSWORD = "bright kidoos"

# ==========================
# HiveMQ Cloud
# ==========================
# MQTT_BROKER = "373fff8f996e47c3900dfaa9512582dc.s1.eu.hivemq.cloud"
# MQTT_PORT = 8883

# MQTT_CLIENT_ID = "PicoW"
# MQTT_USER = "sheljin"
# MQTT_PASSWORD = "Sheljin@123"
TOPIC = b"pico/led"

MQTT_BROKER = "3e3ad36613ca4d72abe952de4bc8014c.s1.eu.hivemq.cloud"
MQTT_PORT = 8883

MQTT_CLIENT_ID = "PicoW"
MQTT_USER = "shelj"
MQTT_PASSWORD = "hello123"

# Built-in LED
led = machine.Pin("LED", machine.Pin.OUT)

# ==========================
# Wi-Fi Connection
# ==========================
wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(SSID, PASSWORD)

print("Connecting Wi-Fi...")

while not wifi.isconnected():
    time.sleep(1)

print("Wi-Fi Connected")

# ==========================
# MQTT Callback
# ==========================
def callback(topic, msg):
    print(topic, msg)

    if msg == b"ON":
        led.value(1)
        print("LED ON")

    elif msg == b"OFF":
        led.value(0)
        print("LED OFF")

# ==========================
# MQTT Connection
# ==========================
client = MQTTClient(
    client_id=MQTT_CLIENT_ID,
    server=MQTT_BROKER,
    port=MQTT_PORT,
    user=MQTT_USER,
    password=MQTT_PASSWORD,
    ssl=True,
    ssl_params={"server_hostname": MQTT_BROKER}
)

client.set_callback(callback)

print("Connecting MQTT...")
client.connect()

client.subscribe(TOPIC)


print("Subscribed to:", TOPIC)

# ==========================
# Main Loop
# ==========================
while True:
    client.check_msg()
    time.sleep(0.1)