import cv2

from ColorMasks.mask import get_color_analysis

IMAGE_PATH = r"C:\Users\Sanjhvi\Desktop\AGRO\sample_apple.png"
image = cv2.imread(IMAGE_PATH)

if image is None:
    raise Exception("Image not found!")

# ======================================
# HSV CONVERSION
# ======================================

hsv = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2HSV
)

# ======================================
# COLOR ANALYSIS
# ======================================

results = get_color_analysis(hsv)

print("\nAPPLE ANALYSIS REPORT")
print("-" * 30)

green_percentage = 0
red_percentage = 0
brown_percentage = 0

for color, data in results.items():

    percentage = data["percentage"]

    print(
        f"{color}: "
        f"{percentage:.2f}%"
    )

    if color == "Green":
        green_percentage = percentage

    elif color == "Red":
        red_percentage = percentage

    elif color == "Brown":
        brown_percentage = percentage

# ======================================
# CLASSIFICATION
# ======================================

if brown_percentage > 40:

    status = "ROTTEN"

elif green_percentage > 60:

    status = "UNRIPE"

else:

    status = "FRESH"

print("\nStatus:", status)


# ======================================
# SHOW ORIGINAL IMAGE
# ======================================

cv2.imshow(
    "Original Image",
    display_image
)

# ======================================
# SHOW ONLY DETECTED MASKS
# ======================================

for color, data in results.items():

    cv2.imshow(
        f"{color} Mask",
        data["mask"]
    )

# ======================================
# DISPLAY FOR 5 SECONDS
# ======================================

cv2.waitKey(5000)

cv2.destroyAllWindows()