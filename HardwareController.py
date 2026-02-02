import RPi.GPIO as GPIO

class HardwareController:
    _instance=None
    __pin_leg_number=22
    __pin_btn_capture_number=12
    __pin_btn_sensor=1

    state_leg=True
    def __new__(cls):
        if cls._instance is None:
            cls._instance=super(HardwareController,cls).__new__(cls)
            return cls._instance
    def __init__(self):
        GPIO.setmode(GPIO.BOARD)
        GPIO.setwarnings(False)
        GPIO.setup(self.__pin_leg_number, GPIO.OUT)
        GPIO.setup(self.__pin_btn_capture_number, GPIO.IN)
        GPIO.setup(self.__pin_btn_capture_number, GPIO.IN, pull_up_down=GPIO.PUD_UP)
        GPIO.add_event_detect(self.__pin_btn_capture_number,GPIO.FALLING,callback=self.ModifyFunctionBtnClick,bouncetime=300)
        GPIO.output(self.__pin_leg_number, GPIO.HIGH)

    def ChangeStateLeg(self):
        if(self.state_leg==False):
             GPIO.output(self.__pin_leg_number, GPIO.HIGH)
             self.state_leg= True
        else:
            GPIO.output(self.__pin_leg_number, GPIO.LOW)
            self.state_leg= False

    def ModifyFunctionBtnClick(a,b):
        print("click")


hw=HardwareController()

    