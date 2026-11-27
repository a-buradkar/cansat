import board
import busio

from digitalio import DigitalInOut, Direction, Pull
from analogio import AnalogIn
from time import sleep

import adafruit_bmp280 as bmp280
import adafruit_lis3dh as lis3dh
import adafruit_rfm9x as rfm9x

def fwrite(dta):
    with open("results.txt", "a") as file:
        file.write(dta)

write_en = not storage.getmount("/").readonly
print("internal file writing enabled:", write_en)
with open("results.txt", "w") as file:
    ...

i2c = busio.I2C(sda=board.GP14, scl=board.GP15)
spi = busio.SPI(clock = board.GP2, MOSI = board.GP3, MISO = board.GP4)
cs = digitalio.DigitalInOut(board.GP6)
reset = digitalio.DigitalInOut(board.GP7)

bmp = bmp280.Adafruit_BMP280_I2C(i2c, address=0x76)
lis = lis3dh.LIS3DH_I2C(i2c)
adc = AnalogIn(board.A0)
rfm = adafruit_rfm9x.RFM9x(spi, cs, reset, 433.0)

print("Components initialised")

lis.range = lis3dh.RANGE_2_G
i=1

rfm.send("i,temp,pressure,x,y,z,voltage")
while True:
    tmp, pss = bmp.temperature, bmp.pressure
    x, y, z = lis.acceleration
    vlt = adc.value * 3.3 / 65536
    
    data = f"{i},{tmp},{pss},{x},{y},{z},{vlt}"
    
    fwrite(data)
    rfm.send(data)
    
    sleep(1)
    i+=1
