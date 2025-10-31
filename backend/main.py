# main.py

import os
from pathlib import Path
# If using faster-whisper or OpenAI Whisper:
from faster_whisper import WhisperModel  # or use your existing Whisper import

# -------------------------
# CONFIG
# -------------------------
MODEL_SIZE = "small"  # Adjust to your model (tiny, base, small, medium, large)
AUDIO_DIR = "audio_files"  # Folder containing audio files

# Example political keywords for detection
POLITICAL_KEYWORDS = [
    "election", "politician", "government", "party",
    "vote", "senate", "minister", "campaign"
]

# -------------------------
# FUNCTIONS
# -------------------------

def detect_blank(text: str) -> bool:
    """Detects if the text is blank or only whitespace."""
    return text.strip() == ""

def detect_political_content(text: str) -> bool:
    """Detects if the text contains political content."""
    text_lower = text.lower()
    for keyword in POLITICAL_KEYWORDS:
        if keyword.lower() in text_lower:
            return True
    return False

def transcribe_audio(audio_path: str) -> str:
    """Transcribes audio file to text using WhisperModel."""
    model = WhisperModel(MODEL_SIZE)
    segments, info = model.transcribe(audio_path)
    
    full_text = ""
    for segment in segments:
        full_text += segment.text + " "
    return full_text.strip()

def analyze_text(text: str) -> dict:
    """Runs both blank detection and political content detection."""
    result = {
        "is_blank": detect_blank(text),
        "political_content": False,
        "message": ""
    }

    if result["is_blank"]:
        result["message"] = "Blank input detected"
        return result

    if detect_political_content(text):
        result["political_content"] = True
        result["message"] = "Political content detected"
        return result

    result["message"] = "Clean content"
    return result

# -------------------------
# MAIN SCRIPT
# -------------------------

if __name__ == "__main__":
    choice = input("Enter 'text' to input text or 'audio' to input audio file: ").strip().lower()

    if choice == "text":
        user_text = input("Enter your text: ")
        result = analyze_text(user_text)
        print(result)

    elif choice == "audio":
        audio_file = input(f"Enter path to audio file (default folder: {AUDIO_DIR}): ").strip()
        audio_path = Path(AUDIO_DIR) / audio_file if not os.path.isabs(audio_file) else audio_file

        if not Path(audio_path).exists():
            print(f"File not found: {audio_path}")
        else:
            transcribed_text = transcribe_audio(str(audio_path))
            print(f"Transcribed Text: {transcribed_text}")
            result = analyze_text(transcribed_text)
            print(result)

    else:
        print("Invalid choice. Please enter 'text' or 'audio'.")
