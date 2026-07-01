import cv2
import numpy as np


def get_brown_percentage(hsv):

    # =====================================
    # LIGHT BROWN MASK
    # =====================================

    lower_light_brown = np.array(
        [10, 40, 80]
    )

    upper_light_brown = np.array(
        [25, 180, 220]
    )

    light_brown_mask = cv2.inRange(
        hsv,
        lower_light_brown,
        upper_light_brown
    )

    # =====================================
    # DARK BROWN MASK
    # =====================================

    lower_dark_brown = np.array(
        [5, 80, 20]
    )

    upper_dark_brown = np.array(
        [20, 255, 120]
    )

    dark_brown_mask = cv2.inRange(
        hsv,
        lower_dark_brown,
        upper_dark_brown
    )

    # =====================================
    # COMBINED BROWN MASK
    # =====================================

    brown_mask = cv2.bitwise_or(
        light_brown_mask,
        dark_brown_mask
    )

    # =====================================
    # PIXEL COUNTS
    # =====================================

    total_pixels = (
        hsv.shape[0]
        * hsv.shape[1]
    )

    light_brown_pixels = (
        cv2.countNonZero(
            light_brown_mask
        )
    )

    dark_brown_pixels = (
        cv2.countNonZero(
            dark_brown_mask
        )
    )

    brown_pixels = (
        cv2.countNonZero(
            brown_mask
        )
    )

    # =====================================
    # PERCENTAGES
    # =====================================

    light_brown_percentage = (
        light_brown_pixels
        / total_pixels
    ) * 100

    dark_brown_percentage = (
        dark_brown_pixels
        / total_pixels
    ) * 100

    brown_percentage = (
        brown_pixels
        / total_pixels
    ) * 100

    # =====================================
    # RETURN
    # =====================================

    return (
        brown_percentage,
        light_brown_percentage,
        dark_brown_percentage,
        brown_mask,
        light_brown_mask,
        dark_brown_mask
    )