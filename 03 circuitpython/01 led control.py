import time
import board
import digitalio

# Initialize the built-in LED
led = digitalio.DigitalInOut(board.LED)
led.direction = digitalio.Direction.OUTPUT

# Blink forever
while True:
    led.value = True      # LED ON
    time.sleep(0.5)       # Wait 0.5 seconds

    led.value = False     # LED OFF
    time.sleep(0.5)       # Wait 0.5 seconds