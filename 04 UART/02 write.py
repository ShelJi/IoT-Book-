from machine import UART,Pin
import time

test_uart=UART(1,baudrate=9600,tx=Pin(4),rx=Pin(5))
while True:
    x=10
    test_uart.write(str(x)) 
    time.sleep(2)
    
    test_uart.write("Aldan")
    time.sleep(2)