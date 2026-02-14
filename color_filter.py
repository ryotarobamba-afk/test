import cv2
import numpy as np

img = cv2.imread('test.png')
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

lower_blue = np.array([100, 50, 50])
upper_blue = np.array([140, 255, 255])

mask1 = cv2.inRange(hsv, lower_blue, upper_blue)

cv2.imshow('Original', img)
cv2.imshow('Mask', mask1)
cv2.waitKey(0)
cv2.destroyAllWindows()
