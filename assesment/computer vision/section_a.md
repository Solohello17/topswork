# Section A: Concept Application

## S1. Computer Vision vs a rules-based filter

Computer Vision is the field where a computer gets meaning from images and videos, such as recognising
objects, faces or text.

A rules-based filter follows fixed conditions, for example "if most pixels are yellow, call it biryani".
Food photos differ in lighting, angle, plate, background and recipe, and different dishes can have the
same colours. A CV model trained on many labelled food photos learns shapes, textures and colours
together, so it handles this variety much better than fixed thresholds.

## S2. Preprocessing large restaurant photos

1. Load the photo and check that it was read.
2. Convert it to grayscale (the model expects one channel).
3. Resize to 128x128. Padding first keeps the food from being stretched. `INTER_AREA` is good for
   shrinking.
4. Scale the pixel values the same way as in training, for example to 0-1.
5. Add the batch and channel dimensions.

Resizing is needed because the model accepts only the input size it was trained on. A 4000x3000 image
also has far more pixels, which costs memory and time.

Grayscale helps when shape and texture matter, such as wrinkles, cracks or missing items, and it uses a
third of the data. It loses important information for freshness, such as browning of fruit, green or
white mould, and dull meat colour. For a real freshness check a model trained on colour images would be
better.

## S3. Normalising rotated bag images

1. **Find the angle and rotate** (`cv2.minAreaRect` on the bag outline, then `cv2.getRotationMatrix2D`
   and `cv2.warpAffine`).
2. **Crop** the lower-right quadrant with NumPy slicing.
3. **Flip** (`cv2.flip`) only if the camera image is mirrored. Flipping a normal image mirrors the text
   and OCR will fail.
4. Then grayscale and thresholding can be applied before OCR.

Rotation must come first because "lower-right" is true only when the image is upright. If we crop before
correcting the angle, we may cut out the wrong area or only part of the label.

## S4. Canny edge detection

1. **Gradient:** finds how fast the brightness changes at each pixel, and in which direction.
2. **Non-maximum suppression:** keeps only the strongest pixel across an edge, so edges become thin.
3. **Hysteresis:** pixels above the high threshold are sure edges. Pixels between the two thresholds are
   kept only if connected to a sure edge. Pixels below the low threshold are removed.

Gaussian blur is used first because noise causes sudden brightness changes that look like edges.

Low thresholds catch faint char marks but also noise and food texture. High thresholds remove noise but
can miss faint marks. A bright plate rim has a very strong edge, so raising thresholds will not remove it
before the char marks. Canny finds brightness *changes*, not darkness. So it is better to first mask the
food area (leaving out the rim) and also use a dark-pixel or colour threshold for charred regions.

## S5. False positives in Haar cascade detection

A Haar cascade looks for patterns of light and dark areas, such as eyes darker than cheeks. Pictures and
decorations can have the same patterns.

- **scaleFactor:** how much the image is shrunk at each step. A larger value such as 1.2 checks fewer
  sizes, so it is faster and may give fewer false detections, but can miss faces.
- **minNeighbors:** how many overlapping detections are needed to accept a face. Increasing it removes
  weak false detections.
- **minSize:** ignores faces smaller than this, such as small photo frames in the background.

If minNeighbors is too high, real faces are missed. For example, at night an agent wearing a helmet and
standing slightly sideways may give only a few detections and will not be detected.

A clear printed face in a frame may still be detected, because it really looks like a face. Checking only
the doorway area, or checking for movement, helps. Face detection also does not prove identity.

## S6. Frame sampling in the kitchen system

Processing every frame misses nothing but needs a lot of CPU and storage, and most frames are almost the
same. Sampling every Nth frame, such as 5 per second, is much lighter but may miss a very short event.

Strategy:

- Sample frames at a fixed interval.
- Compare each sample with the previous one (`cv2.absdiff`). If the change is large, process and save all
  frames for a few seconds.
- Keep a short buffer so that the moment just before the movement is saved too.
- Run each of the three cameras in its own thread and save only motion clips.

`cap.set(cv2.CAP_PROP_POS_FRAMES, n)` jumps to frame number n, so a loop can read frames 0, 10, 20 and so
on. It works for **video files**. A live camera cannot jump ahead, so there we call `cap.grab()` for every
frame and `cap.retrieve()` only for the frames we want.
