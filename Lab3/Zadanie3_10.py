from gpiozero import AngularServo, LED
from time import sleep

servo = AngularServo(24, min_angle=-90, max_angle=90)
led = LED(23)

while True:
    servo.angle = -90
    for _ in range(2):
        led.on()
        sleep(0.5)
        led.off()
        sleep(0.5)
    servo.angle = 90
    for _ in range(5):
        led.on()
        sleep(0.1)
        led.off()
        sleep(0.1)