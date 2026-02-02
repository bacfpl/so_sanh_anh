import tkinter as tk
import capture
import importcv2
import time
import cv2

from PIL import Image, ImageTk
import HardwareController as HWS

compareImg=importcv2.CompareIMG()

hardware=HWS.HardwareController()
cap=capture.Capture()

def buttonCapture_click(event,obj,img):
    #cap=capture.Capture()
    imageCpt=cap.capture() 
    cv2.imwrite('output.bmp',imageCpt)
    kp,des,img=compareImg.getkeymap(img=imageCpt)
    compareImg.keypointsOriginal=kp
    compareImg.desOriginalStream=des
    #new_size = (250, 350)
    img=Image.open('output.bmp')                               
    # Ví dụ: chiều rộng 200px, chiều cao 150px
    #imgshow=img.resize(new_size)
    photo = ImageTk.PhotoImage(img)
    obj.image = photo  # Keep a reference to prevent garbage collection
    obj.config(image=photo)
    hardware.ChangeStateLeg()
    #edit for compare
    

def buttonCapture1_click(event,obj):
    t1=time.time()
   
    imageCpt=cap.capture()
    kp,des,img=compareImg.getkeymap(img=imageCpt)
    res,imgres=compareImg.sosanh(des1=compareImg.desOriginalStream,des2=des,kp1=compareImg.keypointsOriginal,kp2=kp,img1=compareImg.imgOriginalStream,img2=img)
    t2=time.time()
    obj.text = res  # Keep a reference to prevent garbage collection
    obj.config(text="Percent similarity: "+str(res)+"% Time: "+str(t2-t1)+"s")
    if(res<50):
        hardware.ChangeStateLeg()


#def buttonCompare_click(event,obj):
#     res,img,time=compareImg.sosanh(cv2.imread("/home/xuanbacliliana/WORK/img0.jpg"),cv2.imread("/home/xuanbacliliana/WORK/img1.jpg"))
    #cv2.imwrite("/home/xuanbacliliana/WORK/img"+event+".jpg", img)
    #img=Image.open("/home/xuanbacliliana/WORK/img"+event+".jpg")
    #new_size = (250, 350)  # Ví dụ: chiều rộng 200px, chiều cao 150px
    #imgshow=img.resize(new_size)
    #photo = ImageTk.PhotoImage(imgshow)
    #obj.text = res  # Keep a reference to prevent garbage collection
    #obj.config(text="Percent similarity: "+str(res)+"% Time: "+str(time)+"s")
    


window = tk.Tk()
window.geometry("800x500")
window.title("Form ")
window.columnconfigure(250, minsize=250)



image=0
image1=0
image2=0


    # Chuyển đổi ảnh thành định dạng phù hợp với Tkinter

image_label = tk.Label(window,text="No Image")
image_label.place(x=0,y=0)

# Chuyển đổi ảnh thành định dạng phù hợp với Tkinter

image_label1 = tk.Label(window,text="No Image")
image_label1.place(x=260,y=0)

# Chuyển đổi ảnh thành định dạng phù hợp với Tkinter

image_label2 = tk.Label(window)
image_label2.place(x=520,y=0)

lable = tk.Label(window, text="Capture original image:")
lable.place(x=70,y=360)
buttonImgOriginal = tk.Button(window, text="Capture", command=lambda event="1": buttonCapture_click(event, image_label, image))
buttonImgOriginal.place(x=90,y=380)

lable1 = tk.Label(window, text="Capture coppy image:")
lable1.place(x=330,y=360)
obj=image_label1,image1
buttonImgCoppy = tk.Button(window, text="Capture", command=lambda event="0": buttonCapture1_click(event, image_label1))
buttonImgCoppy.place(x=350,y=380)

lable2 = tk.Label(window, text="Result")
lable2.place(x=330+260,y=360)
#buttonImgCoppy = tk.Button(window, text="Compare",command=lambda event="2": buttonCompare_click(event, image_label2))
#buttonImgCoppy.place(x=330+260,y=380)
#hardware.ModifyFunctionBtnClick(buttonCapture_click(None, image_label, image))
window.mainloop()
