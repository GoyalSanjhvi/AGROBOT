import cv2
import numpy as np

def get_green_percentage(hsv):

    lower_green = np.array([35, 40, 40])
    upper_green = np.array([90, 255, 255])

    green_mask = cv2.inRange(
        hsv,
        lower_green,
        upper_green
    )

    green_pixels = cv2.countNonZero(
        green_mask
    )

    total_pixels = (
        green_mask.shape[0]
        * green_mask.shape[1]
    )

    green_percentage = (
        green_pixels
        / total_pixels
    ) * 100

    return green_percentage, green_mask