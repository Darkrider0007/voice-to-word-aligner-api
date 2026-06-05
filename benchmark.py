import os
import json

from app.whisper_service import process_audio

from app.evaluator import (
    calculate_timestamp_metrics
)

# =========================
# CONFIG
# =========================

DATASET_DIR = "Input_Dataset"

OUTPUT_DIR = "outputs"

os.makedirs(
    OUTPUT_DIR,
    exist_ok=True
)

# =========================
# GLOBAL RESULTS
# =========================

overall_results = []

overall_accuracy = 0

overall_error = 0

overall_mae_total = 0

overall_words = 0

processed_samples = 0

# =========================
# LOAD DATASET
# =========================

samples = os.listdir(DATASET_DIR)

# =========================
# LOOP THROUGH SAMPLES
# =========================

for sample in samples:

    sample_path = os.path.join(
        DATASET_DIR,
        sample
    )

    # Skip non-folders
    if not os.path.isdir(sample_path):
        continue

    audio_path = os.path.join(
        sample_path,
        "audio.wav"
    )

    ground_truth_path = os.path.join(
        sample_path,
        "ground_truth.json"
    )

    # Skip incomplete folders
    if not os.path.exists(audio_path):
        continue

    if not os.path.exists(ground_truth_path):
        continue

    print(f"\nProcessing: {sample}")

    # =========================
    # RUN ALIGNMENT
    # =========================

    predicted_words = process_audio(
        audio_path
    )

    # =========================
    # LOAD GROUND TRUTH
    # =========================

    with open(
        ground_truth_path,
        "r",
        encoding="utf-8"
    ) as f:

        ground_truth_words = json.load(f)

    # =========================
    # CALCULATE METRICS
    # =========================

    metrics = calculate_timestamp_metrics(
        ground_truth_words,
        predicted_words
    )

    # =========================
    # GLOBAL STATS
    # =========================

    overall_accuracy += metrics[
        "accuracy_percentage"
    ]

    overall_error += metrics[
        "error_percentage"
    ]

    overall_mae_total += metrics[
        "overall_mae"
    ]

    overall_words += metrics[
        "total_words_compared"
    ]

    processed_samples += 1

    # =========================
    # SAVE RESULT
    # =========================

    result = {
        "sample": sample,
        "metrics": metrics
    }

    overall_results.append(result)

    output_file = os.path.join(
        OUTPUT_DIR,
        f"{sample}_benchmark.json"
    )

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            result,
            f,
            indent=4
        )

    # =========================
    # CONSOLE LOG
    # =========================

    print(
        f"MAE: "
        f"{metrics['overall_mae']} sec"
    )

    print(
        f"Accuracy: "
        f"{metrics['accuracy_percentage']}%"
    )

# =========================
# SAVE BENCHMARK SUMMARY
# =========================

summary_file = os.path.join(
    OUTPUT_DIR,
    "benchmark_summary.json"
)

with open(
    summary_file,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        overall_results,
        f,
        indent=4
    )

# =========================
# FINAL DATASET METRICS
# =========================

if processed_samples > 0:

    dataset_accuracy = (
        overall_accuracy / processed_samples
    )

    dataset_error = (
        overall_error / processed_samples
    )

    dataset_mae = (
        overall_mae_total / processed_samples
    )

else:

    dataset_accuracy = 0
    dataset_error = 0
    dataset_mae = 0

final_summary = {

    "total_samples": processed_samples,

    "total_words_compared": overall_words,

    "dataset_accuracy_percentage": round(
        dataset_accuracy,
        2
    ),

    "dataset_error_percentage": round(
        dataset_error,
        2
    ),

    "dataset_mae": round(
        dataset_mae,
        4
    )
}

# =========================
# SAVE FINAL SUMMARY
# =========================

final_summary_path = os.path.join(
    OUTPUT_DIR,
    "final_summary.json"
)

with open(
    final_summary_path,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        final_summary,
        f,
        indent=4
    )

# =========================
# FINAL CONSOLE OUTPUT
# =========================

print("\n========================")
print("FINAL DATASET RESULTS")
print("========================")

print(
    f"Processed Samples: "
    f"{processed_samples}"
)

print(
    f"Total Words Compared: "
    f"{overall_words}"
)

print(
    f"Dataset MAE: "
    f"{dataset_mae:.4f} sec"
)

print(
    f"Dataset Accuracy: "
    f"{dataset_accuracy:.2f}%"
)

print(
    f"Dataset Error: "
    f"{dataset_error:.2f}%"
)

print("\nBenchmark completed.")