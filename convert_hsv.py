import cv2
import numpy as np

# READ IMAGE
img = cv2.imread("/Users/siddharthmahipal/Desktop/Agro/processed_dataset/test/rotten_orange.png")

# RESIZE
img = cv2.resize(img, (500, 500))

# CONVERT TO HSV
hsv = cv2.cvtColor(
    img,
    cv2.COLOR_BGR2HSV
)

# ORANGE COLOR RANGE
lower_orange = np.array([5, 100, 100])
upper_orange = np.array([25, 255, 255])

# CREATE MASK
mask = cv2.inRange(
    hsv,
    lower_orange,
    upper_orange
)

# SHOW RESULTS
cv2.imshow("Original", img)
cv2.imshow("Mask", mask)


cv2.waitKey(0)
cv2.destroyAllWindows()