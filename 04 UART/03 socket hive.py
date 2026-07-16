from machine import Pin, UART
import network
import socket

# Wi-Fi
ssid = "iot kids"
password = "bright kidoos"

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(ssid, password)

while not wlan.isconnected():
    pass

print("Connected")
print(wlan.ifconfig())

# UART
uart = UART(1, baudrate=9600, tx=Pin(4), rx=Pin(5))

# HTML Page
html = """
<!DOCTYPE html>
<html>
<head>
<title>Pico UART Control</title>
</head>

<body style="text-align:center;font-family:Arial;margin-top:100px;">

<h2>LED Control</h2>

<form action="/on">
<button style="width:150px;height:60px;font-size:20px;background:green;color:white;">
ON
</button>
</form>

<br><br>

<form action="/off">
<button style="width:150px;height:60px;font-size:20px;background:red;color:white;">
OFF
</button>
</form>

</body>
</html>
"""

addr = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
server = socket.socket()
server.bind(addr)
server.listen(1)

print("Server Started")

while True:

    client, address = server.accept()

    request = client.recv(1024).decode()

    print(request)

    if "GET /on" in request:
        uart.write("ON\n")
        print("UART Sent : ON")

    elif "GET /off" in request:
        uart.write("OFF\n")
        print("UART Sent : OFF")

    client.send("HTTP/1.1 200 OK\r\nContent-Type:text/html\r\n\r\n")
    client.send(html)
    client.close()