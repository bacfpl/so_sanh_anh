import cv2
from picamera2 import Picamera2, Preview
from libcamera import Transform
import time
import io

class Capture:
    def __init__(self):
        #self.cam = cv2.VideoCapture(0)  # Open the webcam (index 0)
        #self.cam.set(cv2.CAP_PROP_FRAME_WIDTH, 360)
        #self.cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)
        #self.cap.set(cv2.CAP_PROP_FPS, 10)
        #self.cam.set(cv2.CAP_PROP_EXPOSURE, -6)  # Giá trị này có thể thay đổi tùy thuộc vào camera
        self.picam2 = Picamera2()
       
        config=self.picam2.create_still_configuration({"size":(640,480)},display='main')
        configReview=self.picam2.create_preview_configuration({"size":(640,480)},display='main')
        self.picam2.configure(config)
        self.picam2.configure(configReview)
        
        self.picam2.start_preview(Preview.QTGL)
        self.picam2.start()
        
    def capture(self):
        image =self.picam2.capture_array('main')
        #time.sleep(1)
        #image = io.BytesIO()
        #self.picam2.capture_file(image, format='jpg')
        #ret, image = self.cam.read()
        # Thiết lập kích thước mới
        #width = 300
        #height = 200
        #dim = (width, height)

        # Resize ảnh
        #image = cv2.resize(image, dim, interpolation = cv2.INTER_AREA)  
        #self.cam.release()
        #cv2.destroyAllWindows()
        return image
