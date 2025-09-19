import cv2

# Read an image
img = cv2.imread(r"C:\Users\ASUS\Downloads\blog\goku2.jpg")   # replace with your file path

# Check if image loaded successfully
if img is None:
    print("Error: Could not read image.")
else:
    # Show the image in a window
    cv2.imshow("goku2", img)

    # Wait until a key is pressed, then close
    cv2.waitKey(0)
    cv2.destroyAllWindows()