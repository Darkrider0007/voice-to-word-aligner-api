def calculate_timestamp_metrics(
    ground_truth,
    predicted
):

    total_start_error = 0
    total_end_error = 0
    matched_words = 0

    word_results = []

    min_length = min(
        len(ground_truth),
        len(predicted)
    )

    for i in range(min_length):

        gt = ground_truth[i]
        pred = predicted[i]

        start_error = abs(
            gt["start"] - pred["start"]
        )

        end_error = abs(
            gt["end"] - pred["end"]
        )

        avg_error = (
            start_error + end_error
        ) / 2

        word_results.append({
            "word": gt["word"],

            "ground_truth_start": gt["start"],
            "predicted_start": pred["start"],

            "ground_truth_end": gt["end"],
            "predicted_end": pred["end"],

            "average_error": round(
                avg_error,
                4
            )
        })

        total_start_error += start_error
        total_end_error += end_error

        matched_words += 1

    if matched_words == 0:

        return {
            "mean_start_error": 0,
            "mean_end_error": 0,
            "overall_mae": 0,
            "accuracy_percentage": 0,
            "error_percentage": 0,
            "total_words_compared": 0,
            "word_results": []
        }

    # =========================
    # MEAN ERRORS
    # =========================

    mean_start_error = (
        total_start_error / matched_words
    )

    mean_end_error = (
        total_end_error / matched_words
    )

    overall_mae = (
        mean_start_error + mean_end_error
    ) / 2

    # =========================
    # ACCURACY %
    # =========================

    normalized_error = min(
        overall_mae / 1.0,
        1.0
    )

    accuracy_percentage = (
        1 - normalized_error
    ) * 100

    error_percentage = (
        normalized_error
    ) * 100

    return {

        "mean_start_error": round(
            mean_start_error,
            4
        ),

        "mean_end_error": round(
            mean_end_error,
            4
        ),

        "overall_mae": round(
            overall_mae,
            4
        ),

        "accuracy_percentage": round(
            accuracy_percentage,
            2
        ),

        "error_percentage": round(
            error_percentage,
            2
        ),

        "total_words_compared": matched_words,

        "word_results": word_results
    }