import HardwareController as HWC
import capture as Capture
import time
import importcv2 

hardWare=HWC.HardwareController()
cap =Capture.Capture()
def main():
    while True:
        hardWare.ModifyFunctionBtnClick(CreateOriginalCaptureFunction())
        

def CreateOriginalCaptureFunction():
    originalPicture=cap.capture()
    