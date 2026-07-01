import cv2
import numpy as np

def get_white_percentage(hsv):

    lower_white = np.array([0, 0, 180])
    upper_white = np.array([180, 50, 255])

    white_mask = cv2.inRange(
        hsv,
        lower_white,
        upper_white
    )

    white_pixels = cv2.countNonZero(
        white_mask
    )

    total_pixels = (
        white_mask.shape[0]
        * white_mask.shape[1]
    )

    white_percentage = (
        white_pixels
        / total_pixels
    ) * 100

    return white_percentage, white_mask