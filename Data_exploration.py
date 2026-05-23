import os
import cv2
import random
import numpy as np
import matplotlib.pyplot as plt

# ============================================
# DATASET PATH
# ============================================

DATASET_PATH = r"C:\Users\Sanjhvi\Desktop\AGRO\processed_dataset\train"

VALID_EXTENSIONS = (
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".webp"
)

# ============================================
# EXPLORE DATASET
# ============================================

print("\n" + "=" * 60)
print("DATASET EXPLORATION REPORT")
print("=" * 60)

for class_name in os.listdir(DATASET_PATH):

    class_path = os.path.join(
        DATASET_PATH,
        class_name
    )

    if not os.path.isdir(class_path):
        continue

    images = [
        img
        for img in os.listdir(class_path)
        if img.lower().endswith(
            VALID_EXTENSIONS
        )
    ]

    image_count = len(images)

    print("\n" + "-" * 50)
    print(f"CLASS : {class_name}")
    print(f"TOTAL IMAGES : {image_count}")

    # =====================================
    # IMAGE SIZE ANALYSIS
    # =====================================

    widths = []
    heights = []

    for image_name in images[:100]:

        image_path = os.path.join(
            class_path,
            image_name
        )

        img = cv2.imread(image_path)

        if img is None:
            continue

        h, w = img.shape[:2]

        widths.append(w)
        heights.append(h)

    if widths:

        print(
            f"Average Width  : "
            f"{int(np.mean(widths))}"
        )

        print(
            f"Average Height : "
            f"{int(np.mean(heights))}"
        )

    # =====================================
    # RANDOM IMAGE DISPLAY
    # =====================================

    sample_count = min(5, image_count)

    random_images = random.sample(
        images,
        sample_count
    )

    plt.figure(
        figsize=(15, 4)
    )

    for i, image_name in enumerate(
        random_images
    ):

        image_path = os.path.join(
            class_path,
            image_name
        )

        img = cv2.imread(image_path)

        if img is None:
            continue

        img = cv2.cvtColor(
            img,
            cv2.COLOR_BGR2RGB
        )

        plt.subplot(
            1,
            sample_count,
            i + 1
        )

        plt.imshow(img)

        plt.title(
            image_name[:15],
            fontsize=8
        )

        plt.axis("off")

    plt.suptitle(
        f"{class_name} Samples",
        fontsize=14
    )

    plt.tight_layout()

    plt.show()

print("\n")
print("=" * 60)
print("EXPLORATION COMPLETED")
print("=" * 60)