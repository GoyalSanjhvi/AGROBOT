import os
import cv2

from ColorMasks.mask import get_color_analysis

# ==================================================
# DATASET PATH
# ==================================================

DATASET_PATH = (
    r"C:\Users\Sanjhvi\Desktop\AGRO\processed_dataset\test"
)

# ==================================================
# OUTPUT PATH
# ==================================================

OUTPUT_FOLDER = (
    r"C:\Users\Sanjhvi\Desktop\AGRO\outputs\Dataset_Statistics"
)

os.makedirs(
    OUTPUT_FOLDER,
    exist_ok=True
)

REPORT_FILE = os.path.join(
    OUTPUT_FOLDER,
    "statistics_report.txt"
)

# ==================================================
# LABELS
# ==================================================

LABELS = [
    "freshapples",
    "rottenapples",
    "unripe apple"
]

# ==================================================
# PROCESS EACH CLASS
# ==================================================

report_lines = []

report_lines.append("=" * 60)
report_lines.append("DATASET STATISTICS REPORT")
report_lines.append("=" * 60)

for label in LABELS:

    folder_path = os.path.join(
        DATASET_PATH,
        label
    )

    if not os.path.exists(
        folder_path
    ):
        continue

    print(
        f"\nProcessing {label}..."
    )

    total_green = 0
    total_red = 0
    total_brown = 0
    total_yellow = 0
    total_black = 0

    image_count = 0

    # ==============================================
    # READ IMAGES
    # ==============================================

    for image_name in os.listdir(
        folder_path
    ):

        image_path = os.path.join(
            folder_path,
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

        total_green += green_percentage
        total_red += red_percentage
        total_brown += brown_percentage
        total_yellow += yellow_percentage
        total_black += black_percentage

        image_count += 1

    # ==============================================
    # AVERAGES
    # ==============================================

    if image_count == 0:
        continue

    avg_green = (
        total_green / image_count
    )

    avg_red = (
        total_red / image_count
    )

    avg_brown = (
        total_brown / image_count
    )

    avg_yellow = (
        total_yellow / image_count
    )

    avg_black = (
        total_black / image_count
    )

    report_lines.append("")
    report_lines.append(
        f"{label.upper()}"
    )
    report_lines.append(
        "-" * 40
    )

    report_lines.append(
        f"Images : {image_count}"
    )

    report_lines.append(
        f"Average Green  : {avg_green:.2f}%"
    )

    report_lines.append(
        f"Average Red    : {avg_red:.2f}%"
    )

    report_lines.append(
        f"Average Brown  : {avg_brown:.2f}%"
    )

    report_lines.append(
        f"Average Yellow : {avg_yellow:.2f}%"
    )

    report_lines.append(
        f"Average Black  : {avg_black:.2f}%"
    )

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
# DISPLAY REPORT
# ==================================================

print("\n")

for line in report_lines:

    print(line)

print("\n")
print("=" * 60)
print("STATISTICS REPORT SAVED")
print("=" * 60)

print(
    REPORT_FILE
)