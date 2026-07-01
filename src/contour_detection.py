import cv2


def detect_rotten_regions(
    image,
    brown_mask,
    min_area=100
):

    """
    Detect brown/rotten regions using contours.

    Returns:
        processed_image
        contour_count
        total_area
    """

    processed_image = image.copy()

    contours, _ = cv2.findContours(
        brown_mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    contour_count = 0
    total_area = 0

    for contour in contours:

        area = cv2.contourArea(
            contour
        )

        # Ignore tiny noise
        if area < min_area:
            continue

        contour_count += 1
        total_area += area

        x, y, w, h = cv2.boundingRect(
            contour
        )

        # Draw rectangle
        cv2.drawContours(
        processed_image,
        [contour],
        -1,
        (0, 0, 255),
        3
        )

        # Area label
        cv2.putText(
            processed_image,
            f"Area:{int(area)}",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 0, 255),
            2
        )

    return (
        processed_image,
        contour_count,
        total_area
    )