# Section B - Task 2: Menu Photo Resizer and Colour Channel Analyser

import os
import sys

import cv2

FOLDER = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(FOLDER, "food.jpg")

image = cv2.imread(IMAGE_PATH)
if image is None:
    print("Error: could not read", IMAGE_PATH)
    sys.exit(1)

resized = cv2.resize(image, (256, 256), interpolation=cv2.INTER_AREA)
blue, green, red = cv2.split(resized)

averages = {
    "Blue": blue.mean(),
    "Green": green.mean(),
    "Red": red.mean(),
}

for name, value in averages.items():
    print(f"Average {name} intensity: {value:.2f}")

highest = max(averages, key=averages.get)
print(f"{highest} is the highest channel, so the image leans towards "
      f"{highest.lower()} tones (this includes the plate and background).")

cv2.imshow("Resized 256x256", resized)
cv2.imshow("Blue Channel", blue)
cv2.imshow("Green Channel", green)
cv2.imshow("Red Channel", red)
print("Press any key on an image window to close.")
cv2.waitKey(0)
cv2.destroyAllWindows()
