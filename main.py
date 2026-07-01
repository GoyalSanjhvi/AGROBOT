import cv2

from ColorMasks.mask import get_color_analysis
from classifier import classify_apple
from contour_detection import detect_rotten_regions

# ======================================
# IMAGE PATH
# ======================================

IMAGE_PATH = r"C:\Users\Sanjhvi\Desktop\AGRO\sample_rotten.png"

# ======================================
# LOAD IMAGE
# ======================================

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
print("-" * 40)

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

status, reason = classify_apple(
    green_percentage,
    red_percentage,
    brown_percentage
)

print("\nStatus :", status)
print("Reason :", reason)

# ======================================
# CONTOUR DETECTION
# ======================================

if "Brown" in results:

    processed_image, contour_count, total_area = (
        detect_rotten_regions(
            image,
            results["Brown"]["mask"]
        )
    )

else:

    processed_image = image.copy()
    contour_count = 0
    total_area = 0

print(
    f"\nRotten Regions Found: "
    f"{contour_count}"
)

print(
    f"Total Rotten Area: "
    f"{int(total_area)} pixels"
)

# ======================================
# DISPLAY INFORMATION ON IMAGE
# ======================================

cv2.putText(
    processed_image,
    f"Status: {status}",
    (20, 40),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (0, 255, 0),
    2
)

cv2.putText(
    processed_image,
    f"Green: {green_percentage:.1f}%",
    (20, 80),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.7,
    (0, 255, 0),
    2
)

cv2.putText(
    processed_image,
    f"Red: {red_percentage:.1f}%",
    (20, 120),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.7,
    (0, 0, 255),
    2
)

cv2.putText(
    processed_image,
    f"Brown: {brown_percentage:.1f}%",
    (20, 160),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.7,
    (42, 42, 165),
    2
)

cv2.putText(
    processed_image,
    f"Rotten Regions: {contour_count}",
    (20, 200),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.7,
    (0, 0, 255),
    2
)

# ======================================
# SHOW ANALYSIS IMAGE
# ======================================

cv2.imshow(
    "Apple Analysis",
    processed_image
)

# ======================================
# SHOW DETECTED MASKS
# ======================================

for color, data in results.items():

    cv2.imshow(
        f"{color} Mask",
        data["mask"]
    )

# ======================================
# KEEP WINDOWS OPEN
# ======================================

cv2.waitKey(0)

cv2.destroyAllWindows()