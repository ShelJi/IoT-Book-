from machine import Pin,UART

test_uart2=UART(1,baudrate=9600,tx=Pin(4),rx=Pin(5))

led=Pin("LED",Pin.OUT)

while True:
    if test_uart2.any():
        message=test_uart2.read()
        print(message)
        
        if message=="ON":
            led.value(1)
            
        elif message=="OFF":
            led.value(0)
            
            