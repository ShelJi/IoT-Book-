import network
import socket
import machine
import time
from umqtt import MQTTClient

# ==========================
# Wi-Fi Credentials
# ==========================
SSID = "iot kids"
PASSWORD = "bright kidoos"

# ==========================
# HiveMQ Cloud Details
# ==========================
"""
SERVER = "182.254.130.180"       # Easy IoT MQTT server address
username='yourIotUserName'       # Iot_id on your Easy IoT
password='yourIotPassword'       # Iot_pwd on your Easy IoT
CLIENT_ID = "yourClientID"       # Client ID on your Easy IoT

c = MQTTClient(CLIENT_ID, SERVER,1883,username,password)  # MQTTClient class instance
c.connect()         # mqtt connect
"""
MQTT_BROKER = "3e3ad36613ca4d72abe952de4bc8014c.s1.eu.hivemq.cloud"
MQTT_PORT = 8883

MQTT_CLIENT_ID = "PicoW"
MQTT_USER = "shelj"
MQTT_PASSWORD = "hello123"

TOPIC = b"pico/led"

# ==========================
# Built-in LED
# ==========================
led = machine.Pin("LED", machine.Pin.OUT)

# ==========================
# Connect Wi-Fi
# ==========================
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, PASSWORD)

print("Connecting to Wi-Fi...")

while not wlan.isconnected():
    time.sleep(1)

print("Wi-Fi Connected")
ip = wlan.ifconfig()[0]
print("IP:", ip)

# ==========================
# Connect MQTT
# ==========================
mqtt = MQTTClient(
    client_id=MQTT_CLIENT_ID,
    server=MQTT_BROKER,
    port=MQTT_PORT,
    user=MQTT_USER,
    password=MQTT_PASSWORD,
    ssl=True,
    ssl_params={"server_hostname": MQTT_BROKER}
)

print("Connecting to HiveMQ...")
mqtt.connect()
print("Connected to HiveMQ")

# ==========================
# HTML
# ==========================
html = """
<head>
<title>Pico W LED Control</title>

<style>

button{
    width:180px;
    height:70px;
    font-size:25px;
    margin:20px;
    border:none;
    border-radius:10px;
    cursor:pointer;
}

.on{
    background:green;
    color:white;
}

.off{
    background:red;
    color:white;
}

</style>
</head>

<body>

<h1>Raspberry Pi Pico W LED Control</h1>

<a href="/on">
    <button class="on">LED ON</button>
</a>

<a href="/off">
    <button class="off">LED OFF</button>
</a>

</body>
</html>
"""


# ==========================
# Web Server
# ==========================
addr = socket.getaddrinfo("0.0.0.0",80)[0][-1]

server = socket.socket()
server.bind(addr)
server.listen(1)

print("Web Server Running")
print("http://" + ip)

# ==========================
# Main Loop
# ==========================
while True:

    conn, address = server.accept()

    print("Client:", address)

    request = conn.recv(1024).decode()

    print(request)

    if "GET /on" in request:
        led.value(1)
        print("LED ON")

        mqtt.publish(TOPIC, b"ON")
        print("Published: ON")

    elif "GET /off" in request:
        led.value(0)
        print("LED OFF")

        mqtt.publish(TOPIC, b"OFF")
        print("Published: OFF")

    conn.send(html)
    conn.close()