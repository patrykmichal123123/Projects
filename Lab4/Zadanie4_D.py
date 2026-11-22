from mpu6050 import mpu6050
import board
import adafruit_vl53l0x
import math
import time

mpu = mpu6050(0x68)
i2c = board.I2C()
tof = adafruit_vl53l0x.VL53L0X(i2c)

movement_limit = 12.0

while True:
    a = mpu.get_accel_data()
    magnitude = math.sqrt(a['x']**2 + a['y']**2 + a['z']**2)
    distance = tof.range

    if magnitude > movement_limit and distance < 300:
        print(f"ALARM (Ruch: {magnitude:.2f}, Odleglosc: {distance} mm)")
    else:
        print(f"OK (Ruch: {magnitude:.2f}, Odleglosc: {distance} mm)")

    time.sleep(0.2)
