import RPi.GPIO as GPIO
import time

# Thiết lập chế độ GPIO và chân
GPIO.setmode(GPIO.BOARD)
GPIO.setup(22, GPIO.OUT)
try:
    # Nhấp nháy LED
    while True:
        GPIO.output(22, GPIO.HIGH)
        time.sleep(1)
        GPIO.output(22, GPIO.LOW)
        time.sleep(1)
except KeyboardInterrupt:
    GPIO.cleanup()
