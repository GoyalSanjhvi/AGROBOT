from .green import get_green_percentage
from .red import get_red_percentage
from .brown import get_brown_percentage


def get_color_analysis(hsv):

    results = {}

    # -----------Green-------------

    green_percentage, green_mask = (
        get_green_percentage(hsv)
    )

    if green_percentage > 0:

        results["Green"] = {
            "percentage": green_percentage,
            "mask": green_mask
        }

    # -----------RED-------------

    red_percentage, red_mask = (
        get_red_percentage(hsv)
    )

    if red_percentage > 0:

        results["Red"] = {
            "percentage": red_percentage,
            "mask": red_mask
        }

    # -----------BROWN-------------

    brown_percentage, brown_mask = (
        get_brown_percentage(hsv)
    )

    if brown_percentage > 0:

        results["Brown"] = {
            "percentage": brown_percentage,
            "mask": brown_mask
        }

    return results