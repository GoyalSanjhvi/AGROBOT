import os
import cv2
import random
import shutil

# =====================================================
# PATHS
# =====================================================

TRAIN_INPUT = r"/Users/siddharthmahipal/Downloads/fruit_ripeness_dataset/archive (1)/dataset/train"

TEST_INPUT = r"'/Users/siddharthmahipal/Downloads/fruit_ripeness_dataset/archive (1)/dataset/test'"

OUTPUT_ROOT = r"/Users/siddharthmahipal/Desktop/Agro/processed_dataset"

# =====================================================
# SETTINGS
# =====================================================

TARGET_SIZE = (224, 224)

TRAIN_RATIO = 0.70
VAL_RATIO = 0.20
TEST_RATIO = 0.10

MAX_TRAIN_IMAGES = 1500

VALID_EXTENSIONS = (
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".webp"
)

random.seed(42)

# =====================================================
# CLEAN OUTPUT DIRECTORY
# =====================================================

if os.path.exists(OUTPUT_ROOT):
    shutil.rmtree(OUTPUT_ROOT)

for split in ["train", "validation", "test"]:
    os.makedirs(
        os.path.join(OUTPUT_ROOT, split),
        exist_ok=True
    )

# =====================================================
# READ TRAINING DATA
# =====================================================

print("\nScanning dataset...")

class_images = {}
class_counts = {}

for class_name in os.listdir(TRAIN_INPUT):

    class_path = os.path.join(
        TRAIN_INPUT,
        class_name
    )

    if not os.path.isdir(class_path):
        continue

    valid_images = []

    for image_name in os.listdir(class_path):

        if not image_name.lower().endswith(
            VALID_EXTENSIONS
        ):
            continue

        img_path = os.path.join(
            class_path,
            image_name
        )

        img = cv2.imread(img_path)

        if img is not None:
            valid_images.append(image_name)

    class_images[class_name] = valid_images
    class_counts[class_name] = len(valid_images)

# =====================================================
# ORIGINAL COUNTS
# =====================================================

print("\nOriginal Counts")

for cls, count in class_counts.items():
    print(f"{cls:<20} {count}")

# =====================================================
# DETERMINE BALANCED SIZE
# =====================================================

smallest_class = min(
    class_counts.values()
)

required_total = int(
    MAX_TRAIN_IMAGES / TRAIN_RATIO
)

balanced_size = min(
    smallest_class,
    required_total
)

print("\nSmallest Class:", smallest_class)
print("Required Total :", required_total)
print("Balanced Size  :", balanced_size)

# =====================================================
# SPLIT COUNTS
# =====================================================

train_count = int(
    balanced_size * TRAIN_RATIO
)

validation_count = int(
    balanced_size * VAL_RATIO
)

test_count = (
    balanced_size
    - train_count
    - validation_count
)

print("\nFinal Split Per Class")

print("Train      :", train_count)
print("Validation :", validation_count)
print("Test       :", test_count)

# =====================================================
# PROCESS EACH CLASS
# =====================================================

for class_name, images in class_images.items():

    random.shuffle(images)

    selected = random.sample(
        images,
        balanced_size
    )

    train_imgs = selected[
        :train_count
    ]

    validation_imgs = selected[
        train_count:
        train_count + validation_count
    ]

    test_imgs = selected[
        train_count + validation_count:
    ]

    split_map = {
        "train": train_imgs,
        "validation": validation_imgs,
        "test": test_imgs
    }

    for split_name, split_images in split_map.items():

        output_folder = os.path.join(
            OUTPUT_ROOT,
            split_name,
            class_name
        )

        os.makedirs(
            output_folder,
            exist_ok=True
        )

        for image_name in split_images:

            source_path = os.path.join(
                TRAIN_INPUT,
                class_name,
                image_name
            )

            img = cv2.imread(
                source_path
            )

            if img is None:
                continue

            img = cv2.resize(
                img,
                TARGET_SIZE
            )

            save_path = os.path.join(
                output_folder,
                image_name
            )

            cv2.imwrite(
                save_path,
                img
            )

# =====================================================
# REPORT
# =====================================================

print("\n" + "=" * 60)
print("FINAL DATASET")
print("=" * 60)

for split in [
    "train",
    "validation",
    "test"
]:

    print(f"\n{split.upper()}")

    split_path = os.path.join(
        OUTPUT_ROOT,
        split
    )

    for class_name in os.listdir(
        split_path
    ):

        folder = os.path.join(
            split_path,
            class_name
        )

        count = len(
            os.listdir(folder)
        )

        print(
            f"{class_name:<20} {count}"
        )

print("\nImage Size :", TARGET_SIZE)
print("Output     :", OUTPUT_ROOT)

print("\nDataset preparation completed.")