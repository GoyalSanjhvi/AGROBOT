import cv2
import numpy as np

def get_brown_percentage(hsv):

    # Brown color range
    lower_brown = np.array([5, 50, 20])
    upper_brown = np.array([25, 255, 200])

    brown_mask = cv2.inRange(
        hsv,
        lower_brown,
        upper_brown
    )

    # Count brown pixels
    brown_pixels = cv2.countNonZero(
        brown_mask
    )

    total_pixels = (
        brown_mask.shape[0]
        * brown_mask.shape[1]
    )

    brown_percentage = (
        brown_pixels
        / total_pixels
    ) * 100

    return brown_percentage, brown_mask