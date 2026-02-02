import cv2
import numpy as np

# Load two images: one as a reference and the other for matching
img1 = cv2.imread('D:\\WORKING\\so_sanh_anh\\original\\z5996421016320_4d34a9f1ebb40276f04e4d7f6f6cc96e.jpg', cv2.IMREAD_GRAYSCALE)  # Reference image
img2 = cv2.imread('D:\\WORKING\\so_sanh_anh\\coppy\\z5996421036753_3a10cb5c579fe82ca5a726e752c671f9.jpg', cv2.IMREAD_GRAYSCALE)  # Image to match

# Step 1: Apply Canny Edge Detector
edges1 = cv2.Canny(img1, 100, 200)
edges2 = cv2.Canny(img2, 100, 200)

# Step 2: Initialize ORB detector for feature extraction
orb = cv2.ORB_create()

# Find keypoints and descriptors with ORB
kp1, des1 = orb.detectAndCompute(edges1, None)
kp2, des2 = orb.detectAndCompute(edges2, None)

# Step 3: Matching descriptors using BFMatcher (Brute Force Matcher)
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
matches = bf.match(des1, des2)

# Sort matches by distance (lower distance means better match)
matches = sorted(matches, key=lambda x: x.distance)

# Draw matches on the images
match_img = cv2.drawMatches(img1, kp1, img2, kp2, matches[:100], None, flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)

# Show the resulting matched image
cv2.imshow('Matches', match_img)
cv2.waitKey(0)
cv2.destroyAllWindows()


