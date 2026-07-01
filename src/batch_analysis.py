
import os
import cv2

from ColorMasks.mask import get_color_analysis
from classifier.apple_classifier_v2 import classify_apple

# ==================================================
# DATASET PATH
# ==================================================

TEST_DATASET = (
    r"C:\Users\Sanjhvi\Desktop\AGRO\processed_dataset\test"
)

# ==================================================
# OUTPUT FOLDER
# ==================================================

OUTPUT_FOLDER = (
    r"C:\Users\Sanjhvi\Desktop\AGRO\outputs\Overall_Test"
)

os.makedirs(
    OUTPUT_FOLDER,
    exist_ok=True
)

REPORT_FILE = os.path.join(
    OUTPUT_FOLDER,
    "batch_report.txt"
)

MISCLASSIFIED_FILE = os.path.join(
    OUTPUT_FOLDER,
    "misclassified_images.txt"
)

CONFUSION_FILE = os.path.join(
    OUTPUT_FOLDER,
    "confusion_matrix.txt"
)

# ==================================================
# LABEL MAPPING
# ==================================================

LABEL_MAP = {
    "freshapples": "FRESH",
    "rottenapples": "ROTTEN",
    "unripe apple": "UNRIPE"
}

# ==================================================
# STATISTICS
# ==================================================

class_total = {
    "FRESH": 0,
    "ROTTEN": 0,
    "UNRIPE": 0
}

class_correct = {
    "FRESH": 0,
    "ROTTEN": 0,
    "UNRIPE": 0
}

total_images = 0
correct_predictions = 0

misclassified = []

# ==================================================
# CONFUSION MATRIX
# ==================================================

confusion = {
    "FRESH": {
        "FRESH": 0,
        "ROTTEN": 0,
        "UNRIPE": 0
    },

    "ROTTEN": {
        "FRESH": 0,
        "ROTTEN": 0,
        "UNRIPE": 0
    },

    "UNRIPE": {
        "FRESH": 0,
        "ROTTEN": 0,
        "UNRIPE": 0
    }
}

# ==================================================
# PROCESS DATASET
# ==================================================

for folder_name in os.listdir(TEST_DATASET):

    folder_path = os.path.join(
        TEST_DATASET,
        folder_name
    )

    if not os.path.isdir(folder_path):
        continue

    if folder_name not in LABEL_MAP:
        print(
            f"Skipping unknown folder: "
            f"{folder_name}"
        )
        continue

    actual_label = LABEL_MAP[
        folder_name
    ]

    print(
        f"\nProcessing Class: "
        f"{actual_label}"
    )

    for image_name in os.listdir(folder_path):

        image_path = os.path.join(
            folder_path,
            image_name
        )

        image = cv2.imread(
            image_path
        )

        if image is None:
            continue

        # ==========================================
        # HSV CONVERSION
        # ==========================================

        hsv = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2HSV
        )

        # ==========================================
        # COLOR ANALYSIS
        # ==========================================

        results = get_color_analysis(
            hsv
        )

        green_percentage = 0
        red_percentage = 0
        brown_percentage = 0
        yellow_percentage = 0
        black_percentage = 0

        for color, data in results.items():

            percentage = data[
                "percentage"
            ]

            if color == "Green":

                green_percentage = percentage

            elif color == "Red":

                red_percentage = percentage

            elif color == "Brown":

                brown_percentage = percentage

            elif color == "Yellow":

                yellow_percentage = percentage

            elif color == "Black":

                black_percentage = percentage

        # ==========================================
        # CLASSIFICATION
        # ==========================================

        predicted_label, reason = (
            classify_apple(
                green_percentage,
                red_percentage,
                brown_percentage,
                yellow_percentage,
                black_percentage
            )
        )

        # ==========================================
        # UPDATE CONFUSION MATRIX
        # ==========================================

        confusion[
            actual_label
        ][
            predicted_label
        ] += 1

        # ==========================================
        # UPDATE STATS
        # ==========================================

        total_images += 1

        class_total[
            actual_label
        ] += 1

        if predicted_label == actual_label:

            correct_predictions += 1

            class_correct[
                actual_label
            ] += 1

        else:

            misclassified.append(
                f"{image_name}"
                f" | Actual: {actual_label}"
                f" | Predicted: {predicted_label}"
                f" | Green: {green_percentage:.2f}%"
                f" | Red: {red_percentage:.2f}%"
                f" | Brown: {brown_percentage:.2f}%"
                f" | Yellow: {yellow_percentage:.2f}%"
                f" | Black: {black_percentage:.2f}%"
                f" | Reason: {reason}"
            )

# ==================================================
# GENERATE REPORT
# ==================================================

report_lines = []

report_lines.append("=" * 60)
report_lines.append("BATCH ANALYSIS REPORT")
report_lines.append("=" * 60)

print("\n")
print("=" * 60)
print("BATCH ANALYSIS REPORT")
print("=" * 60)

for class_name in class_total:

    total = class_total[class_name]
    correct = class_correct[class_name]

    if total == 0:

        accuracy = 0

    else:

        accuracy = (
            correct / total
        ) * 100

    wrong = total - correct

    line = (
        f"{class_name:<10}"
        f" Accuracy : "
        f"{accuracy:.2f}%"
    )

    print(line)

    report_lines.append(line)

    report_lines.append(
        f"Total Images : {total}"
    )

    report_lines.append(
        f"Correct Predictions : {correct}"
    )

    report_lines.append(
        f"Wrong Predictions : {wrong}"
    )

    report_lines.append("")

# ==================================================
# OVERALL ACCURACY
# ==================================================

if total_images == 0:

    overall_accuracy = 0

else:

    overall_accuracy = (
        correct_predictions
        / total_images
    ) * 100

overall_line = (
    f"Overall Accuracy : "
    f"{overall_accuracy:.2f}%"
)

images_line = (
    f"Total Images : "
    f"{total_images}"
)

print("\n" + overall_line)
print(images_line)

report_lines.append(overall_line)
report_lines.append(images_line)

# ==================================================
# CONFUSION MATRIX
# ==================================================

confusion_lines = []

confusion_lines.append("=" * 60)
confusion_lines.append("CONFUSION MATRIX")
confusion_lines.append("=" * 60)

confusion_lines.append(
    "              FRESH   ROTTEN   UNRIPE"
)

for actual in confusion:

    row = (
        f"{actual:<10} "
        f"{confusion[actual]['FRESH']:<8}"
        f"{confusion[actual]['ROTTEN']:<9}"
        f"{confusion[actual]['UNRIPE']:<8}"
    )

    confusion_lines.append(row)

print("\n")
print("=" * 60)
print("CONFUSION MATRIX")
print("=" * 60)

for line in confusion_lines[3:]:

    print(line)

# ==================================================
# SAVE REPORT
# ==================================================

with open(
    REPORT_FILE,
    "w",
    encoding="utf-8"
) as file:

    for line in report_lines:

        file.write(
            line + "\n"
        )

# ==================================================
# SAVE MISCLASSIFIED IMAGES
# ==================================================

with open(
    MISCLASSIFIED_FILE,
    "w",
    encoding="utf-8"
) as file:

    if len(misclassified) == 0:

        file.write(
            "No misclassified images found.\n"
        )

    else:

        for item in misclassified:

            file.write(
                item + "\n"
            )

# ==================================================
# SAVE CONFUSION MATRIX
# ==================================================

with open(
    CONFUSION_FILE,
    "w",
    encoding="utf-8"
) as file:

    for line in confusion_lines:

        file.write(
            line + "\n"
        )

# ==================================================
# FINAL MESSAGE
# ==================================================

print("\n")
print("=" * 60)
print("REPORT SAVED SUCCESSFULLY")
print("=" * 60)

print(
    f"\nBatch Report:\n{REPORT_FILE}"
)

print(
    f"\nMisclassified Images:\n{MISCLASSIFIED_FILE}"
)

print(
    f"\nConfusion Matrix:\n{CONFUSION_FILE}"
)

