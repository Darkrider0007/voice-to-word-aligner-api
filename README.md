# Voice-to-Word Aligner API

A CPU-compatible FastAPI application that generates word-level timestamps from audio files using WhisperX.

The application accepts:

* Audio File (`.wav`)
* Transcript File (`.txt`)

and returns:

* JSON output with word-level timestamps
* Downloadable alignment result file
* Log file for tracking processing steps

---

# Features

* Word-level timestamp generation
* FastAPI REST API
* Downloadable JSON output
* Logging support
* CPU-only compatible
* Virtual environment setup
* Swagger API documentation
* Benchmarking support
* Accuracy percentage calculation
* MAE (Mean Absolute Error) calculation

---

# Tech Stack

* Python 3.10
* FastAPI
* WhisperX
* PyTorch (CPU)
* Uvicorn


---

# Project Structure

```text
voice-to-word-aligner-api/
│
├── app/
│   ├── main.py
│   ├── whisper_service.py
│   ├── evaluator.py
│   └── logger_config.py
│
├── Input_Dataset/
│   ├── sample_1/
│   │   ├── audio.wav
│   │   ├── transcript.txt
│   │   └── ground_truth.json
│   │
│   ├── sample_2/
│   └── ...
│
├── outputs/
│
├── logs/
│
├── temp/
│
├── benchmark.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Application Workflow

```text
Upload Audio + Transcript
        ↓
WhisperX Transcription
        ↓
Word Alignment
        ↓
Generate Word-Level Timestamps
        ↓
Save JSON Output
        ↓
Return Downloadable JSON File
```

---

# Benchmark Workflow

```text
Dataset Audio + Ground Truth
            ↓
Run WhisperX Alignment
            ↓
Compare Predicted vs Actual Timestamps
            ↓
Calculate MAE
            ↓
Calculate Accuracy %
            ↓
Generate Benchmark Reports
```

---

# Prerequisites

Install:

* Python 3.10

---

# Step 1 — Install Python 3.10

Download Python 3.10:

<https://www.python.org/downloads/release/python-31011/>

IMPORTANT:

* Enable "Add Python to PATH"

Verify installation:

```bash
python --version
```

Expected:

```text
Python 3.10.x
```

---

# Step 2 — Clone Repository

```bash
git clone <your-github-repository-url>
```

Move into project:

```bash
cd voice-to-word-aligner-api
```

---

# Step 3 — Create Virtual Environment

```bash
py -3.10 -m venv .venv
```

Activate virtual environment.

## Windows

```bash
.venv\Scripts\activate
```

---

# Step 4 — Upgrade pip

```bash
python -m pip install --upgrade pip
```

---

# Step 5 — Install CPU PyTorch

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
```

---

# Step 6 — Install Other Requirements

```bash
pip install -r requirements.txt
```

---

# Step 7 — Create Required Folders

```bash
mkdir logs outputs temp
```

---

# Step 8 — Run Application

```bash
uvicorn app.main:app --reload
```

Expected:

```text
Uvicorn running on http://127.0.0.1:8000
```

---

# Swagger API Documentation

Open:

```text
http://127.0.0.1:8000/docs
```

You can test the API directly from Swagger UI.

---

# API Endpoint

## POST `/align`

### Request

Upload:

* Audio File (`.wav`)
* Transcript File (`.txt`)

### Response

Downloadable JSON file containing word timestamps.

---

# Example JSON Output

```json
{
    "words": [
        {
            "word": "Hello",
            "start": 0.42,
            "end": 0.78
        },
        {
            "word": "everyone",
            "start": 0.79,
            "end": 1.21
        }
    ]
}
```

---

# Logging

Logs are automatically generated inside:

```text
logs/app.log
```

Example:

```text
2026-06-04 13:45:21 | INFO | Loading WhisperX model...
2026-06-04 13:46:20 | INFO | Transcription completed
2026-06-04 13:46:24 | INFO | Alignment completed
```

---

# Benchmark Dataset Structure

```text
Input_Dataset/
│
├── sample_1/
│   ├── audio.wav
│   ├── transcript.txt
│   └── ground_truth.json
│
├── sample_2/
│
└── ...
```

---

# Ground Truth Format

```json
[
    {
        "word": "hello",
        "start": 0.22,
        "end": 0.58
    },
    {
        "word": "world",
        "start": 0.60,
        "end": 0.91
    }
]
```

---

# Run Benchmark

```bash
python benchmark.py
```

---

# Benchmark Metrics

The benchmark system calculates:

* Mean Start Error
* Mean End Error
* MAE (Mean Absolute Error)
* Accuracy Percentage
* Error Percentage

---

# Accuracy Formula

```text
Accuracy % = (1 - normalized_error) * 100
```

Lower MAE = Higher Accuracy.

---

# Benchmark Output Files

Generated inside:

```text
outputs/
```

Files:

```text
sample_1_benchmark.json
sample_2_benchmark.json
benchmark_summary.json
final_summary.json
```

---

# Example Final Summary

```json
{
    "total_samples": 10,
    "total_words_compared": 482,
    "dataset_accuracy_percentage": 96.41,
    "dataset_error_percentage": 3.59,
    "dataset_mae": 0.0312
}
```

---

# CPU Compatibility

This project is optimized for:

* CPU-only machines
* No GPU required
* Low-memory systems

Recommended model:

```python
model_size = "base"
```

---

# Notes

* First model download may take time.
* WhisperX downloads models automatically.
* FFmpeg is required.
* Benchmarking works offline once the dataset is prepared.
---

# Author

Rohan Gope
