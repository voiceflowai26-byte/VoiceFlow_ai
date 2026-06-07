# VoiceFlow - AI Voice Cloning & Text-to-Speech

## 1. Project Overview
VoiceFlow is a professional, web-based AI voice cloning and speech synthesis application. Powered by **Coqui XTTS-v2** and built on a **Flask** backend, the application allows users to generate highly realistic, emotion-rich audio from text. It supports zero-shot voice cloning, meaning it can perfectly replicate a speaker's voice using only a 6-second reference audio clip. 

The application features a premium, ultra-modern "Milk White" Light Theme interface and supports a hybrid AI architecture to accommodate both high-fidelity cloning and generic voice synthesis for unsupported regional languages (like Tamil).

## 2. Key Features
* **Zero-Shot Voice Cloning:** Upload a 6-second `.wav` file to instantly clone any voice.
* **Hybrid Engine Architecture:** 
  * Uses **XTTS-v2** for 17+ supported languages (English, Hindi, French, Spanish, etc.) allowing perfect voice cloning.
  * Uses **Google TTS (gTTS)** as a fallback engine to provide standard voice support for regional languages like Tamil.
* **Multi-Lingual Support:** Generate audio seamlessly across global languages.
* **Premium User Interface:** A sleek, responsive, glassmorphism-inspired UI built with Bootstrap 5, featuring live character counting, a built-in audio player, and a historical generations list.
* **Secure & Local:** All audio processing and AI generation happens entirely on your local machine, ensuring absolute privacy for your voice data.

## 3. Technology Stack
* **Backend:** Python, Flask, Werkzeug
* **AI/Machine Learning:** PyTorch, Coqui TTS (XTTS-v2), Transformers
* **Audio Processing:** Librosa, Soundfile, Wave
* **Frontend:** HTML5, Vanilla CSS (Custom Light Theme), JavaScript, Bootstrap 5

## 4. Prerequisites
Before running the application, ensure your system has the following installed:
1. **Python 3.10.x or 3.11.x** (Do not use Python 3.12+ as it lacks compatibility with certain PyTorch/TTS dependencies).
2. **Microsoft Visual C++ Build Tools** (Required for compiling deep learning packages).
3. **FFmpeg** (Recommended for advanced audio format handling).

## 5. Installation Guide

**Step 1: Open Terminal in the Project Folder**
Navigate to the `Voice_Bot` directory in your terminal or command prompt.

**Step 2: Create a Virtual Environment (Highly Recommended)**
```bash
python -m venv venv
venv\Scripts\activate
```

**Step 3: Install Required Dependencies**
Ensure you have the correct versions of PyTorch and TTS installed to avoid conflicts.
```bash
pip install -r requirements.txt
```
*(Note: If you run into Torchaudio loading errors, ensure `torch==2.5.1` and `torchaudio==2.5.1` are pinned).*

**Step 4: Prepare Voice Samples**
Place your 6-second, 22050Hz `.wav` reference audio files in the `voices/` directory (e.g., `voice1.wav`, `voice2.wav`).

## 6. How to Run the Application

**Step 1: Start the Backend Server**
While inside your activated virtual environment, run the Flask application:
```bash
python app.py
```

**Step 2: Download AI Models (First Time Only)**
The first time you run the app, it will automatically download the XTTS-v2 AI models (approx. 2GB). Please be patient. Once you see `Model loaded successfully` in the terminal, the server is ready.

**Step 3: Open the Dashboard**
Open your web browser and navigate to:
```
http://localhost:5000
```

## 7. Usage Instructions
1. **Select Voice Profile:** Choose a voice from the dropdown (mapped to your local `voices/` directory).
2. **Select Language:** Choose your desired output language. (Note: Selecting "Tamil" will bypass voice cloning and use a standard high-quality generic voice).
3. **Input Text:** Type or paste your text. Use proper punctuation (commas and periods) for the best pacing and breath control.
4. **Generate:** Click the "Generate Speech" button.
5. **Playback & Download:** Listen to the result in the audio player and click "Download" to save the `.wav` file to your computer.
