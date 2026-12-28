# Section B - Task 3: Packaging Label Transformer and Edge Scanner

import os
import sys

import cv2

FOLDER = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(FOLDER, "label.jpg")

image = cv2.imread(IMAGE_PATH)
if image is None:
    print("Error: could not read", IMAGE_PATH)
    sys.exit(1)

# Rotate 90 degrees clockwise (a negative angle means clockwise)
height, width = image.shape[:2]
center = ((width - 1) / 2, (height - 1) / 2)
matrix = cv2.getRotationMatrix2D(center, -90, 1.0)

# Width and height swap after rotating, so shift the image into the new frame
matrix[0, 2] += (height - width) / 2
matrix[1, 2] += (width - height) / 2
rotated = cv2.warpAffine(image, matrix, (height, width))

# Crop the lower-right quadrant
new_height, new_width = rotated.shape[:2]
cropped = rotated[new_height // 2:, new_width // 2:]

flipped = cv2.flip(cropped, 1)  # 1 means horizontal

blurred = cv2.GaussianBlur(flipped, (5, 5), 0)
edges = cv2.Canny(blurred, 50, 150)

if cv2.imwrite(os.path.join(FOLDER, "label_edges.jpg"), edges):
    print("Saved edge map as label_edges.jpg")

cv2.imshow("1 - Rotated", rotated)
cv2.imshow("2 - Cropped", cropped)
cv2.imshow("3 - Flipped", flipped)
cv2.imshow("Label Edges", edges)
print("Press any key on an image window to close.")
cv2.waitKey(0)
cv2.destroyAllWindows()
