import board
import busio

from digitalio import DigitalInOut, Direction, Pull
from time import sleep

import adafruit_rfm9x as rfm9x

def fwrite(dta):
    with open("data.txt", "a") as file:
        file.write(dta)
    
with open("data.txt", "w") as file:
    ...
        
spi = busio.SPI(clock=board.GP18, MISO=board.GP20, MOSI=board.GP19)
cs = DigitalInOut(board.GP21)
reset= DigitalInOut(board.GP17)

rfm = rfm9x.RFM9X_SPI(spi, cs, reset, 433.0)


while True:
    msg = str(rfm.receive(), 'ascii')

    if msg is not None:
        # i, tmp, pss, x, y, z, vlt = message.split(",")
        print(msg[:msg.index(",")], "RSSI:", rfm.rssi())
        fwrite(msg)

    sleep(0.1)