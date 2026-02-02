import cv2
import numpy as np
import os
import time

class CompareIMG:
    # Đọc ảnh
  imgOriginalStream=None
  imgCopyStream=None
  keypointsOriginal=None
  desOriginalStream=None
  sift=None
  ort=None
  def __init__(self):

      self.t_lower=50
      self.t_upper=150
      self.orb = cv2.ORB_create()
      self.sift=cv2.SIFT_create()





  def resize(self,img):
    # Thay đổi kích thước ảnh
    height, width = img.shape[:4]
    new_width = 500
    new_height = int(height * new_width / width)  # Tỉ lệ giữ nguyên

    resized_img = cv2.resize(img, (new_width, new_height))
    return resized_img



  def editImg(self,img):
    img = self.resize(img)  # Resize the original image
    img = self.sharpen_image(img)  # Apply sharpening
    img = self.candy(img)  # Apply Canny edge detection
    return img

  def sharpen_image(img, amount=1.5, blur_size=5):
    """
    Làm nét ảnh bằng phương pháp unsharp masking

    Args:
        img: Ảnh đầu vào
        amount: Mức độ làm nét (giá trị càng lớn, ảnh càng sắc nét)
        blur_size: Kích thước kernel dùng để làm mờ ảnh

    Returns:
        Ảnh đã được làm nét
    """

    # Tạo ảnh mờ
    blurred_img = cv2.GaussianBlur(img, (blur_size, blur_size), 0)

    # Tính toán sự khác biệt và kết hợp
    sharpened_img = cv2.addWeighted(img, amount, blurred_img, -1 * (amount - 1), 0)

    return sharpened_img
  def getkeymapByORBDetecter(self,img):

    # lam min anh
    #img = cv2.GaussianBlur(img, (5, 5), 0)
    kp, des = self.orb.detectAndCompute(img,None)
    return kp, des,img
  
  def getkeymap(self,img,detector):    

    sift=cv2.SIFT_create()
    # lam min anh
    #img = cv2.GaussianBlur(img, (5, 5), 0)
    kp, des = detector.detectAndCompute(img,None)
    return kp, des,img
  

  
  def sosanh(self,des1,des2,kp1,kp2,img1,img2):
    
    # Khởi tạo matcher
    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    matches = bf.knnMatch(des1,des2,k=2)
    print(des1)
    # Áp dụng ratio test để loại bỏ các match không tốt
    good = []
    for m,n in matches:
        if m.distance < .75*n.distance:
            good.append([m])

    # Vẽ các match
    img3 = cv2.drawMatchesKnn(img1,kp1,img2,kp2,good,None,flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)

    if len(matches)==0:
        percent_similar=0
    else:
        percent_similar = len(good) / len(matches) * 100
    print("Phần trăm giống nhau:", percent_similar)
    #t2=time.time()
    #rint('Elapsed time: {} seconds'.format((t2 - t1)))

    # Hiển thị kết quả
    #img3=None
    img3 = cv2.resize(img3, (800, 500))
    cv2.imshow('img3',img3)
    # cv2.imshow('img1',img1)
    # cv2.imshow('img2',img2)
    cv2.waitKey(0)
    return percent_similar, img3



