import cv2
import numpy as np

def get_orange_percentage(hsv):

    lower_orange = np.array([10, 100, 100])
    upper_orange = np.array([20, 255, 255])

    orange_mask = cv2.inRange(
        hsv,
        lower_orange,
        upper_orange
    )

    orange_pixels = cv2.countNonZero(
        orange_mask
    )

    total_pixels = (
        orange_mask.shape[0]
        * orange_mask.shape[1]
    )

    orange_percentage = (
        orange_pixels
        / total_pixels
    ) * 100

    return orange_percentage, orange_mask