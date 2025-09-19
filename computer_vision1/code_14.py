import cv2
import numpy as np

# Load the image
# Make sure to save the image you provided as "person.jpg" in the same directory as this script.
img = cv2.imread("Moodmate\computer_vision\person.jpg")

# Check if the image loaded successfully
if img is None:
    print("Error: Could not load image. Please ensure 'person.jpg' is in the same directory.")
    exit()

# Create a mask image, initialized to zeros (unknown)
mask = np.zeros(img.shape[:2], np.uint8)

# These arrays are used internally by GrabCut
bgdModel = np.zeros((1, 65), np.float64)
fgdModel = np.zeros((1, 65), np.float64)

# Define the new rectangle (Region of Interest)
# The format is (x, y, width, height)
# x, y are the top-left corner coordinates
# width, height are the dimensions of the rectangle
# I've adjusted these values to roughly encompass the person in your uploaded image.
# You might need to fine-tune these slightly for optimal results.
rect = (50, 20, img.shape[1] - 100, img.shape[0] - 40) # Approximately (50, 20, 650, 460) for a 750x500 image

# Apply the GrabCut algorithm
# 5 is the number of iterations
cv2.grabCut(img, mask, rect, bgdModel, fgdModel, 5, cv2.GC_INIT_WITH_RECT)

# Create a new mask where confirmed background (0) and probable background (2) are set to 0 (black)
# and probable foreground (2) and confirmed foreground (1) are set to 1 (white).
mask2 = np.where((mask == cv2.GC_BGD) | (mask == cv2.GC_PR_BGD), 0, 1).astype("uint8")

# Apply this mask to the original image to extract the foreground
# np.newaxis is used to expand mask2 to 3 dimensions to match img
result = img * mask2[:, :, np.newaxis]

# Display the original image and the extracted foreground
cv2.imshow("Original", img)
cv2.imshow("Foreground Extracted", result)

# Wait for a key press and then close all windows
cv2.waitKey(0)
cv2.destroyAllWindows()
# import cv2
# import numpy as np

# img = cv2.imread("person.jpg")
# mask = np.zeros(img.shape[:2], np.uint8)

# bgdModel = np.zeros((1, 65), np.float64)
# fgdModel = np.zeros((1, 65), np.float64)

# rect = (50, 50, 400, 500)  # ROI

# cv2.grabCut(img, mask, rect, bgdModel, fgdModel, 5, cv2.GC_INIT_WITH_RECT)

# mask2 = np.where((mask == 2) | (mask == 0), 0, 1).astype("uint8")
# result = img * mask2[:, :, np.newaxis]

# cv2.imshow("Original", img)
# cv2.imshow("Foreground Extracted", result)
# cv2.waitKey(0)
# cv2.destroyAllWindows()