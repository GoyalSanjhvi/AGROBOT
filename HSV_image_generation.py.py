import cv2
import os
import matplotlib.pyplot as plt

# ==========================================
# INPUT IMAGE
# ==========================================

IMAGE_PATH = r"C:\Users\Sanjhvi\Desktop\AGRO\sample_apple.png"

# ==========================================
# OUTPUT LOCATION
# ==========================================

OUTPUT_FOLDER = r"C:\Users\Sanjhvi\Desktop\AGRO\HSV_Output"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# ==========================================
# LOAD IMAGE
# ==========================================

image = cv2.imread(IMAGE_PATH)

if image is None:
    raise Exception(
        f"Could not read image:\n{IMAGE_PATH}"
    )

# ==========================================
# CONVERT TO HSV
# ==========================================

hsv = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2HSV
)

# ==========================================
# SPLIT CHANNELS
# ==========================================

hue, saturation, value = cv2.split(hsv)

# ==========================================
# SAVE OUTPUTS
# ==========================================

cv2.imwrite(
    os.path.join(
        OUTPUT_FOLDER,
        "original.jpg"
    ),
    image
)

cv2.imwrite(
    os.path.join(
        OUTPUT_FOLDER,
        "hsv_image.jpg"
    ),
    hsv
)

cv2.imwrite(
    os.path.join(
        OUTPUT_FOLDER,
        "hue_channel.jpg"
    ),
    hue
)

cv2.imwrite(
    os.path.join(
        OUTPUT_FOLDER,
        "saturation_channel.jpg"
    ),
    saturation
)

cv2.imwrite(
    os.path.join(
        OUTPUT_FOLDER,
        "value_channel.jpg"
    ),
    value
)

print("\nSaved Outputs To:")
print(OUTPUT_FOLDER)

# ==========================================
# DISPLAY RESULTS
# ==========================================

image_rgb = cv2.cvtColor(
    image,
    cv2.COLOR_BGR2RGB
)

plt.figure(figsize=(15,8))

plt.subplot(2,3,1)
plt.imshow(image_rgb)
plt.title("Original Image")
plt.axis("off")

plt.subplot(2,3,2)
plt.imshow(hue, cmap="gray")
plt.title("Hue Channel")
plt.axis("off")

plt.subplot(2,3,3)
plt.imshow(saturation, cmap="gray")
plt.title("Saturation Channel")
plt.axis("off")

plt.subplot(2,3,4)
plt.imshow(value, cmap="gray")
plt.title("Value Channel")
plt.axis("off")

plt.subplot(2,3,5)
plt.imshow(
    cv2.cvtColor(
        hsv,
        cv2.COLOR_HSV2RGB
    )
)
plt.title("HSV Visualization")
plt.axis("off")

plt.tight_layout()
plt.show()

print("\nDone.")