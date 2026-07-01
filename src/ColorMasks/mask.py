from .green import get_green_percentage
from .red import get_red_percentage
from .brown import get_brown_percentage
from .yellow import get_yellow_percentage
from .orange import get_orange_percentage
from .black import get_black_percentage
from .white import get_white_percentage


def get_color_analysis(hsv):

    results = {}

    # ----------- GREEN -------------

    green_percentage, green_mask = (
        get_green_percentage(hsv)
    )

    if green_percentage > 0:

        results["Green"] = {
            "percentage": green_percentage,
            "mask": green_mask
        }

    # ----------- RED -------------

    red_percentage, red_mask = (
        get_red_percentage(hsv)
    )

    if red_percentage > 0:

        results["Red"] = {
            "percentage": red_percentage,
            "mask": red_mask
        }

    # ----------- BROWN -------------

    (
    brown_percentage,
    light_brown_percentage,
    dark_brown_percentage,
    brown_mask,
    light_brown_mask,
    dark_brown_mask
    ) = get_brown_percentage(hsv)

    if brown_percentage > 0:

        results["Brown"] = {
            "percentage": brown_percentage,
            "mask": brown_mask
        }

    if light_brown_percentage > 0:

        results["Light Brown"] = {
            "percentage": light_brown_percentage,
            "mask": light_brown_mask
        }   

    if dark_brown_percentage > 0:

        results["Dark Brown"] = {
            "percentage": dark_brown_percentage,
            "mask": dark_brown_mask
        }

    # ----------- YELLOW -------------

    yellow_percentage, yellow_mask = (
        get_yellow_percentage(hsv)
    )

    if yellow_percentage > 0:

        results["Yellow"] = {
            "percentage": yellow_percentage,
            "mask": yellow_mask
        }

    # ----------- ORANGE -------------

    orange_percentage, orange_mask = (
        get_orange_percentage(hsv)
    )

    if orange_percentage > 0:

        results["Orange"] = {
            "percentage": orange_percentage,
            "mask": orange_mask
        }

    # ----------- BLACK -------------

    black_percentage, black_mask = (
        get_black_percentage(hsv)
    )

    if black_percentage > 0:

        results["Black"] = {
            "percentage": black_percentage,
            "mask": black_mask
        }

    # ----------- WHITE -------------

    white_percentage, white_mask = (
        get_white_percentage(hsv)
    )

    if white_percentage > 0:

        results["White"] = {
            "percentage": white_percentage,
            "mask": white_mask
        }

    return results