import cv2
import numpy as np

def get_black_percentage(hsv):

    lower_black = np.array([0, 0, 0])
    upper_black = np.array([180, 255, 50])

    black_mask = cv2.inRange(
        hsv,
        lower_black,
        upper_black
    )

    black_pixels = cv2.countNonZero(
        black_mask
    )

    total_pixels = (
        black_mask.shape[0]
        * black_mask.shape[1]
    )

    black_percentage = (
        black_pixels
        / total_pixels
    ) * 100

    return black_percentage, black_mask