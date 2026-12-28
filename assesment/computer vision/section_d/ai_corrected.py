# Food image edge detection pipeline
# Usage: python ai_corrected.py [image path]

import os
import sys

import cv2

FOLDER = os.path.dirname(os.path.abspath(__file__))

# Use the given image, or food.jpg kept next to this program
if len(sys.argv) > 1:
    image_path = sys.argv[1]
else:
    image_path = os.path.join(FOLDER, "food.jpg")

image = cv2.imread(image_path)
if image is None:
    print("Could not read", image_path)
    sys.exit(1)

resized = cv2.resize(image, (300, 300), interpolation=cv2.INTER_AREA)
gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(gray, (5, 5), 0)

# Set the Canny thresholds for each image using Otsu's method
otsu_value, _ = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
high = int(otsu_value)
low = high // 2
edges = cv2.Canny(blurred, low, high)

edge_pixels = cv2.countNonZero(edges)
print("Canny thresholds:", low, high)
print("Total edge pixels:", edge_pixels)

# Both images need 3 channels before they can be joined
edges_bgr = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
combined = cv2.hconcat([resized, edges_bgr])

output_path = os.path.join(FOLDER, "ai_edge_output.jpg")
if not cv2.imwrite(output_path, edges):
    print("Could not save", output_path)
    sys.exit(1)
print(f"Saved ai_edge_output.jpg with {edge_pixels} edge pixels")

cv2.imshow("Original and Edges", combined)
cv2.waitKey(0)
cv2.destroyAllWindows()
