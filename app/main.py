from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse

import os
import shutil
import uuid
import json

from app.whisper_service import process_audio
from app.logger_config import logger

app = FastAPI(
    title="Voice Word Alignment API"
)

TEMP_DIR = "temp"
OUTPUT_DIR = "outputs"

os.makedirs(TEMP_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


@app.post("/align")
async def align_audio(
    audio: UploadFile = File(...),
    transcript: UploadFile = File(...)
):

    file_id = str(uuid.uuid4())

    logger.info(f"New alignment request: {file_id}")

    audio_path = os.path.join(
        TEMP_DIR,
        f"{file_id}.wav"
    )

    transcript_path = os.path.join(
        TEMP_DIR,
        f"{file_id}.txt"
    )

    output_json_path = os.path.join(
        OUTPUT_DIR,
        f"{file_id}.json"
    )

    # Save uploaded files
    with open(audio_path, "wb") as buffer:
        shutil.copyfileobj(audio.file, buffer)

    with open(transcript_path, "wb") as buffer:
        shutil.copyfileobj(transcript.file, buffer)

    logger.info("Files uploaded successfully")

    # Process audio
    result = process_audio(audio_path)

    # Save JSON output
    with open(output_json_path, "w", encoding="utf-8") as json_file:
        json.dump(result, json_file, indent=4)

    logger.info(f"JSON output saved: {output_json_path}")

    # Return downloadable file
    return FileResponse(
        path=output_json_path,
        media_type="application/json",
        filename="alignment_output.json"
    )