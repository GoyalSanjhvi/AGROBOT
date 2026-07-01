def classify_apple(
    green_percentage,
    red_percentage,
    brown_percentage,
    yellow_percentage,
    black_percentage
):

    fresh_score = 0
    rotten_score = 0
    unripe_score = 0

    # FRESH
    fresh_score += red_percentage * 2
    fresh_score -= brown_percentage
    fresh_score -= black_percentage

    # ROTTEN
    rotten_score += brown_percentage * 2
    rotten_score += black_percentage * 2

    # UNRIPE
    unripe_score += green_percentage * 2
    unripe_score += yellow_percentage

    scores = {
        "FRESH": fresh_score,
        "ROTTEN": rotten_score,
        "UNRIPE": unripe_score
    }

    prediction = max(
        scores,
        key=scores.get
    )

    reason = (
        f"Fresh={fresh_score:.2f}, "
        f"Rotten={rotten_score:.2f}, "
        f"Unripe={unripe_score:.2f}"
    )

    return prediction, reason