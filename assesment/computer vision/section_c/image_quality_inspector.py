# Section C - Food Delivery Image Quality Inspector

import os

import cv2

EDGE_LIMIT = 5000

MENU = """
===== Food Delivery Image Quality Inspector =====
1. Load and inspect image
2. Resize and analyse colour channels
3. Apply transformation pipeline
4. Run edge-based quality scan
5. Exit"""


def show_windows(images):
    """Show each image in its own window until a key is pressed."""
    for title, image in images.items():
        cv2.imshow(title, image)
    print("Press any key on an image window to continue.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def load_image():
    """Load an image, print its details and save a grayscale copy."""
    path = input("Enter image path: ").strip().strip('"')
    image = cv2.imread(path)
    if image is None:
        print("Error: could not read the image. Check the path.")
        return None

    height, width, channels = image.shape
    print("Height:", height, " Width:", width, " Channels:", channels)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray_path = os.path.splitext(path)[0] + "_gray.jpg"
    if cv2.imwrite(gray_path, gray):
        print("Saved:", gray_path)

    show_windows({"Original": image, "Grayscale": gray})
    return image


def analyse_channels(image):
    """Resize to 256x256 and print the average of each channel."""
    resized = cv2.resize(image, (256, 256), interpolation=cv2.INTER_AREA)
    blue, green, red = cv2.split(resized)

    print(f"Average Blue : {blue.mean():.2f}")
    print(f"Average Green: {green.mean():.2f}")
    print(f"Average Red  : {red.mean():.2f}")

    show_windows({"Blue Channel": blue, "Green Channel": green, "Red Channel": red})


def rotate_image(image, angle):
    """Rotate by any angle and enlarge the frame so no corner is cut off."""
    height, width = image.shape[:2]
    matrix = cv2.getRotationMatrix2D((width / 2, height / 2), angle, 1.0)

    cos = abs(matrix[0, 0])
    sin = abs(matrix[0, 1])
    new_width = int(round(height * sin + width * cos))
    new_height = int(round(height * cos + width * sin))

    matrix[0, 2] += (new_width - width) / 2
    matrix[1, 2] += (new_height - height) / 2
    return cv2.warpAffine(image, matrix, (new_width, new_height))


def transform_image(image):
    """Rotate, crop the central 60% and flip horizontally."""
    try:
        angle = float(input("Enter angle in degrees (positive is anticlockwise): "))
        rotated = rotate_image(image, angle)
    except (ValueError, OverflowError, cv2.error):
        print("Invalid angle. Enter a number such as 45 or -90.")
        return

    # Leaving out 20% on every side keeps the central 60%
    height, width = rotated.shape[:2]
    cropped = rotated[int(height * 0.2):int(height * 0.8),
                      int(width * 0.2):int(width * 0.8)]
    flipped = cv2.flip(cropped, 1)

    show_windows({"Rotated": rotated, "Cropped": cropped, "Flipped": flipped})


def quality_scan(image):
    """Count edge pixels and give a quality verdict."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, 50, 150)

    count = cv2.countNonZero(edges)
    print("Edge pixels:", count)
    if count > EDGE_LIMIT:
        print("Verdict: High texture (good detail)")
    else:
        print("Verdict: Low texture (may need re-shoot)")

    show_windows({"Edge Map": edges})


def main():
    image = None
    operations = {"2": analyse_channels, "3": transform_image, "4": quality_scan}

    while True:
        print(MENU)
        try:
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                loaded = load_image()
                if loaded is not None:
                    image = loaded
            elif choice in operations:
                if image is None:
                    print("Load an image first (option 1).")
                else:
                    operations[choice](image)
            elif choice == "5":
                break
            else:
                print("Invalid choice. Enter 1 to 5.")
        except (EOFError, KeyboardInterrupt):
            break

    print("Goodbye!")


if __name__ == "__main__":
    main()
