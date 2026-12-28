# Food image edge detection pipeline

import cv2

image = cv2.imread("food.jpg")
if image is None:
    print("Could not read food.jpg")
    exit()

resized = cv2.resize(image, (300, 300))
gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(gray, (5, 5), 0)
edges = cv2.Canny(blurred, 100, 200)

edge_pixels = cv2.countNonZero(edges)
print("Total edge pixels:", edge_pixels)

# Both images need 3 channels before they can be joined
edges_bgr = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
combined = cv2.hconcat([resized, edges_bgr])

cv2.imwrite("ai_edge_output.jpg", edges)
print(f"Saved ai_edge_output.jpg with {edge_pixels} edge pixels")

cv2.imshow("Original and Edges", combined)
cv2.waitKey(0)
cv2.destroyAllWindows()
