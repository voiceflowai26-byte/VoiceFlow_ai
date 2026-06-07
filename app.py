import os
import uuid
try:
    import torch
except ImportError:
    torch = None
import wave
import struct
import time
import glob
from gtts import gTTS
from flask import Flask, render_template, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename

# Auto-agree to Coqui TOS to prevent interactive prompts blocking the app
os.environ["COQUI_TOS_AGREED"] = "1"
try:
    from TTS.api import TTS
except ImportError:
    TTS = None

app = Flask(__name__)

# Constants
MAX_TEXT_LENGTH = 5000
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUTS_DIR = os.path.join(BASE_DIR, 'outputs')
VOICES_DIR = os.path.join(BASE_DIR, 'voices')

# Ensure directories exist
os.makedirs(OUTPUTS_DIR, exist_ok=True)
os.makedirs(VOICES_DIR, exist_ok=True)

# Generate dummy voice files for testing if they don't exist
def create_dummy_wav(filepath):
    if not os.path.exists(filepath):
        with wave.open(filepath, 'w') as f:
            f.setnchannels(1)
            f.setsampwidth(2)
            f.setframerate(22050)
            # Write 1 second of silence
            for _ in range(22050):
                f.writeframes(struct.pack('<h', 0))

VOICE_MAP = {
    "Voice 1": os.path.join(VOICES_DIR, "voice1.wav"),
    "Voice 2": os.path.join(VOICES_DIR, "voice2.wav"),
    "Voice 3": os.path.join(VOICES_DIR, "voice3.wav"),
    "Voice 4": os.path.join(VOICES_DIR, "voice4.wav"),
    "Voice 5": os.path.join(VOICES_DIR, "voice5.wav"),
    "Voice 6": os.path.join(VOICES_DIR, "voice6.wav"),
    "Voice 7": os.path.join(VOICES_DIR, "voice7.wav"),
    "Voice 8": os.path.join(VOICES_DIR, "voice8.wav")
}

SUPPORTED_LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Italian": "it",
    "Portuguese": "pt",
    "Polish": "pl",
    "Turkish": "tr",
    "Russian": "ru",
    "Dutch": "nl",
    "Czech": "cs",
    "Arabic": "ar",
    "Chinese": "zh-cn",
    "Japanese": "ja",
    "Hungarian": "hu",
    "Korean": "ko",
    "Tamil (Standard Voice)": "ta"
}

for voice_path in VOICE_MAP.values():
    create_dummy_wav(voice_path)

# Initialize TTS model globally, so it loads once on startup
device = "cuda" if (torch is not None and torch.cuda.is_available()) else "cpu"
if TTS is not None:
    print(f"Loading XTTS-v2 model on {device}...")
    try:
        tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(device)
        print("Model loaded successfully.")
    except Exception as e:
        print(f"Error loading model: {e}")
        tts = None
else:
    print("Coqui TTS not available. Using gTTS engine fallback for all synthesis.")
    tts = None

@app.route('/')
def index():
    return render_template('index.html', voices=list(VOICE_MAP.keys()), languages=SUPPORTED_LANGUAGES)

def cleanup_old_audio():
    """Deletes audio files older than 1 hour to prevent disk bloat."""
    try:
        current_time = time.time()
        for f in glob.glob(os.path.join(OUTPUTS_DIR, "*.wav")):
            creation_time = os.path.getctime(f)
            if (current_time - creation_time) > 3600:
                os.remove(f)
    except Exception as e:
        print(f"Cleanup error: {e}")

@app.route('/generate', methods=['POST'])
def generate():
    cleanup_old_audio()
    
    data = request.json
    if not data:
        return jsonify({"success": False, "error": "Invalid JSON request."}), 400

    text = data.get('text', '').strip()
    
    # AI models often skip the last word if there is no ending punctuation
    if text and text[-1] not in ['.', '!', '?']:
        text += '.'
        
    voice = data.get('voice', '')
    language = data.get('language', 'en')
    speed = float(data.get('speed', 1.0))

    # Validation
    if not text:
        return jsonify({"success": False, "error": "Text cannot be empty."}), 400

    if len(text) > MAX_TEXT_LENGTH:
        return jsonify({"success": False, "error": f"Text exceeds maximum length of {MAX_TEXT_LENGTH} characters."}), 400

    if voice not in VOICE_MAP:
        return jsonify({"success": False, "error": "Invalid voice selection."}), 400

    if language not in SUPPORTED_LANGUAGES.values():
        return jsonify({"success": False, "error": "Invalid language selection."}), 400

    speaker_wav = VOICE_MAP[voice]
    if not os.path.exists(speaker_wav):
        return jsonify({"success": False, "error": "Selected voice file is missing on the server."}), 500

    # Generation
    try:
        # Generate a unique filename using UUID
        filename = f"{uuid.uuid4()}.wav"
        output_path = os.path.join(OUTPUTS_DIR, filename)
        
        if language == "ta" or tts is None:
            # Hybrid mode / Fallback mode: Use gTTS
            is_slow = True if speed < 1.0 else False
            gtts_lang = language
            if gtts_lang == "zh-cn":
                gtts_lang = "zh"
            tts_ta = gTTS(text=text, lang=gtts_lang, slow=is_slow)
            tts_ta.save(output_path)
        else:
            # Use XTTS-v2 for Voice Cloning in supported languages
            tts.tts_to_file(
                text=text,
                speaker_wav=speaker_wav,
                language=language,
                file_path=output_path,
                speed=speed
            )
        
        return jsonify({
            "success": True,
            "audio_url": f"/outputs/{filename}",
            "filename": filename,
            "fallback_used": (tts is None)
        })
        
    except Exception as e:
        print(f"Generation error: {e}")
        return jsonify({"success": False, "error": "An error occurred during audio generation."}), 500

@app.route('/outputs/<filename>')
def serve_output(filename):
    # Secure filename to prevent path traversal attacks
    filename = secure_filename(filename)
    return send_from_directory(OUTPUTS_DIR, filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
