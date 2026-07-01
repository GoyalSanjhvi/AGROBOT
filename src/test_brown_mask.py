import os
import cv2
import numpy as np

# ==================================================
# FRESH APPLE FOLDER
# ==================================================

FRESH_FOLDER = (
    r"C:\Users\Sanjhvi\Desktop\AGRO\processed_dataset\test\freshapples"
)

# ==================================================
# BROWN MASK RANGE
# ==================================================

lower_brown = np.array(
    [5, 50, 20]
)

upper_brown = np.array(
    [25, 255, 200]
)

# ==================================================
# GET FIRST 20 IMAGES
# ==================================================

image_files = os.listdir(
    FRESH_FOLDER
)[:20]

# ==================================================
# PROCESS IMAGES
# ==================================================

for image_name in image_files:

    image_path = os.path.join(
        FRESH_FOLDER,
        image_name
    )

    image = cv2.imread(
        image_path
    )

    if image is None:
        continue

    hsv = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2HSV
    )

    # ==========================================
    # BROWN MASK
    # ==========================================

    brown_mask = cv2.inRange(
        hsv,
        lower_brown,
        upper_brown
    )

    # ==========================================
    # HIGHLIGHT BROWN AREA
    # ==========================================

    highlighted = image.copy()

    highlighted[
        brown_mask > 0
    ] = [0, 0, 255]

    # ==========================================
    # DISPLAY
    # ==========================================

    print(
        f"\nShowing: {image_name}"
    )

    cv2.imshow(
        "Original Image",
        image
    )

    cv2.imshow(
        "Brown Mask",
        brown_mask
    )

    cv2.imshow(
        "Brown Regions Highlighted",
        highlighted
    )

    print(
        "Press any key for next image..."
    )

    cv2.waitKey(0)

# ==================================================
# CLEANUP
# ==================================================

cv2.destroyAllWindows()