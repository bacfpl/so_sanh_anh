import RPi.GPIO as GPIO
import time

button_pin = 12  # Replace with your desired pin

GPIO.setmode(GPIO.BOARD)
GPIO.setup(button_pin, GPIO.IN, pull_up_down=GPIO.PUD_UP)

try:
    while True:
        if GPIO.input(button_pin) == GPIO.LOW:
            print("Button pressed!")
            # Perform your action here
        time.sleep(0.1)

except KeyboardInterrupt:
    GPIO.cleanup()