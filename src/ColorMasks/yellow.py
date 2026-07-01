import cv2
import numpy as np

def get_yellow_percentage(hsv):

    lower_yellow = np.array([20, 50, 50])
    upper_yellow = np.array([35, 255, 255])

    yellow_mask = cv2.inRange(
        hsv,
        lower_yellow,
        upper_yellow
    )

    yellow_pixels = cv2.countNonZero(
        yellow_mask
    )

    total_pixels = (
        yellow_mask.shape[0]
        * yellow_mask.shape[1]
    )

    yellow_percentage = (
        yellow_pixels
        / total_pixels
    ) * 100

    return yellow_percentage, yellow_mask