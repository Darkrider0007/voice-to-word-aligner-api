import whisperx

from app.logger_config import logger

DEVICE = "cpu"

logger.info("Loading WhisperX model...")

model = whisperx.load_model(
    "base",
    DEVICE,
    compute_type="int8"
)

logger.info("WhisperX model loaded successfully")


def process_audio(audio_path: str):

    logger.info(f"Processing audio file: {audio_path}")

    audio = whisperx.load_audio(audio_path)

    result = model.transcribe(audio)

    logger.info("Transcription completed")

    model_a, metadata = whisperx.load_align_model(
        language_code=result["language"],
        device=DEVICE
    )

    logger.info("Alignment model loaded")

    aligned_result = whisperx.align(
        result["segments"],
        model_a,
        metadata,
        audio,
        DEVICE
    )

    logger.info("Alignment completed")

    words = []

    for segment in aligned_result["segments"]:

        if "words" in segment:

            for word in segment["words"]:

                words.append({
                    "word": word.get("word", ""),
                    "start": round(word.get("start", 0), 3),
                    "end": round(word.get("end", 0), 3)
                })

    logger.info(f"Generated {len(words)} word timestamps")

    return words