import cv2
import numpy as np

img = cv2.imread('test.png')
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

lower_red = np.array([0, 120, 70])
upper_red = np.array([10, 255, 255])

mask1 = cv2.inRange(hsv, lower_red, upper_red)

cv2.imshow('Original', img)
cv2.imshow('Mask', mask1)
cv2.waitKey(0)
cv2.destroyAllWindows()

divm