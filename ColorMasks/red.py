import cv2
import numpy as np

def get_red_percentage(hsv):

    # Red color range 1
    lower_red1 = np.array([0, 120, 70])
    upper_red1 = np.array([10, 255, 255])

    # Red color range 2
    lower_red2 = np.array([170, 120, 70])
    upper_red2 = np.array([180, 255, 255])

    mask1 = cv2.inRange(
        hsv,
        lower_red1,
        upper_red1
    )

    mask2 = cv2.inRange(
        hsv,
        lower_red2,
        upper_red2
    )

    red_mask = cv2.bitwise_or(
        mask1,
        mask2
    )

    red_pixels = cv2.countNonZero(
        red_mask
    )

    total_pixels = (
        red_mask.shape[0]
        * red_mask.shape[1]
    )

    red_percentage = (
        red_pixels
        / total_pixels
    ) * 100

    return red_percentage, red_mask