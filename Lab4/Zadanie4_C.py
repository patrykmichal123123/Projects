from mpu6050 import mpu6050
import time

sensor = mpu6050(0x68)
max_x, max_y, max_z = 0.0, 0.0, 0.0

start_time = time.time()
print("Pomiar przez 10 sekund...")

while time.time() - start_time < 10:
    gyro = sensor.get_gyro_data()
    max_x = max(max_x, abs(gyro['x']))
    max_y = max(max_y, abs(gyro['y']))
    max_z = max(max_z, abs(gyro['z']))
    time.sleep(0.05)

print("Maksymalna predkosc obrotowa:")
print(f"X: {max_x:.1f} deg/s")
print(f"Y: {max_y:.1f} deg/s")
print(f"Z: {max_z:.1f} deg/s")
