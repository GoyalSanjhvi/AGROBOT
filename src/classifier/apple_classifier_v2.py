# -------- APPLE CLASSIFIER V2 --------
# Distance Based Classification


def classify_apple(
    green_percentage,
    red_percentage,
    brown_percentage,
    yellow_percentage,
    black_percentage
):

    # =====================================
    # DATASET AVERAGES
    # =====================================

    FRESH = {
        "green": 11.55,
        "red": 26.71,
        "brown": 18.93,
        "yellow": 8.06,
        "black": 10.03
    }

    ROTTEN = {
        "green": 0.04,
        "red": 17.31,
        "brown": 28.82,
        "yellow": 9.29,
        "black": 11.29
    }

    UNRIPE = {
        "green": 36.67,
        "red": 4.10,
        "brown": 24.14,
        "yellow": 18.58,
        "black": 7.92
    }

    # =====================================
    # DISTANCE FROM FRESH
    # =====================================

    fresh_distance = (

        abs(
            green_percentage
            - FRESH["green"]
        )

        +

        abs(
            red_percentage
            - FRESH["red"]
        )

        +

        abs(
            brown_percentage
            - FRESH["brown"]
        )

        +

        abs(
            yellow_percentage
            - FRESH["yellow"]
        )

        +

        abs(
            black_percentage
            - FRESH["black"]
        )

    )

    # =====================================
    # DISTANCE FROM ROTTEN
    # =====================================

    rotten_distance = (

        abs(
            green_percentage
            - ROTTEN["green"]
        )

        +

        abs(
            red_percentage
            - ROTTEN["red"]
        )

        +

        abs(
            brown_percentage
            - ROTTEN["brown"]
        )

        +

        abs(
            yellow_percentage
            - ROTTEN["yellow"]
        )

        +

        abs(
            black_percentage
            - ROTTEN["black"]
        )

    )

    # =====================================
    # DISTANCE FROM UNRIPE
    # =====================================

    unripe_distance = (

        abs(
            green_percentage
            - UNRIPE["green"]
        )

        +

        abs(
            red_percentage
            - UNRIPE["red"]
        )

        +

        abs(
            brown_percentage
            - UNRIPE["brown"]
        )

        +

        abs(
            yellow_percentage
            - UNRIPE["yellow"]
        )

        +

        abs(
            black_percentage
            - UNRIPE["black"]
        )

    )

    # =====================================
    # STORE DISTANCES
    # =====================================

    distances = {

        "FRESH":
            fresh_distance,

        "ROTTEN":
            rotten_distance,

        "UNRIPE":
            unripe_distance

    }

    # =====================================
    # PICK SMALLEST DISTANCE
    # =====================================

    prediction = min(
        distances,
        key=distances.get
    )

    # =====================================
    # REASON
    # =====================================

    reason = (

        f"Fresh Distance="
        f"{fresh_distance:.2f}, "

        f"Rotten Distance="
        f"{rotten_distance:.2f}, "

        f"Unripe Distance="
        f"{unripe_distance:.2f}"

    )

    return (
        prediction,
        reason
    )