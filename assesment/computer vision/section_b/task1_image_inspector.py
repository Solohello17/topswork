# Section B - Task 1: Food Image Loader and Inspector

import os
import sys

import cv2

FOLDER = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(FOLDER, "food.jpg")

image = cv2.imread(IMAGE_PATH)
if image is None:
    print("Error: could not read", IMAGE_PATH)
    sys.exit(1)

height, width, channels = image.shape
print("Height  :", height)
print("Width   :", width)
print("Channels:", channels)

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

saved_path = os.path.join(FOLDER, "grayscale_food.jpg")
if cv2.imwrite(saved_path, gray):
    print("Saved grayscale image as grayscale_food.jpg")

cv2.imshow("Original Image", image)
cv2.imshow("Grayscale Image", gray)
print("Press any key on an image window to close.")
cv2.waitKey(0)
cv2.destroyAllWindows()
