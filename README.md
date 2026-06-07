<div align="center">
  <img src="logo.png" alt="Data Flow Logo" width="680" style="border-radius: 10px; margin-bottom: 20px;">
  <h1>VoiceFlow - AI Voice Cloning & Text-to-Speech</h1>
  <h3><i>Developed by Data Flow</i></h3>
</div>

<br>

## 1. Project Overview
VoiceFlow is a professional, web-based AI voice cloning and speech synthesis application developed exclusively by **Data Flow**. Powered by **Coqui XTTS-v2** and built on a robust **Flask** backend, the application allows users to generate highly realistic, emotion-rich audio from text. It supports zero-shot voice cloning, meaning it can perfectly replicate a speaker's voice using only a 6-second reference audio clip. 

The application features a premium, ultra-modern "Milk White" Light Theme interface and supports a hybrid AI architecture to accommodate both high-fidelity cloning and generic voice synthesis for unsupported regional languages (like Tamil).

## 2. Key Features
* **Zero-Shot Voice Cloning:** Upload a 6-second `.wav` file to instantly clone any voice.
* **Hybrid Engine Architecture:** 
  * Uses **XTTS-v2** for 17+ supported languages (English, Hindi, French, Spanish, etc.) allowing perfect voice cloning.
  * Uses **Google TTS (gTTS)** as a fallback engine to provide standard voice support for regional languages like Tamil.
* **Multi-Lingual Support:** Generate audio seamlessly across global languages.
* **Advanced Speed Control:** Control speech pacing from 0.75x up to 2.0x.
* **Secure & Local:** All audio processing and AI generation happens entirely on your local machine.

## 3. Technology Stack
* **Backend:** Python, Flask, Werkzeug
* **AI/Machine Learning:** PyTorch, Coqui TTS (XTTS-v2), Transformers
* **Frontend:** HTML5, Vanilla CSS, JavaScript, Bootstrap 5

## 4. Prerequisites
Before running the application, ensure your system has the following installed:
1. **Visual Studio Code (VS Code)** or Visual Studio.
2. **Python 3.10.x or 3.11.x** (Do not use Python 3.12+).
3. **Microsoft Visual C++ Build Tools** (Required for PyTorch).

## 5. Visual Studio Installation & Run Procedure

**Step 1: Open Project in Visual Studio Code**
1. Open Visual Studio Code.
2. Click **File > Open Folder...** and select the `Voice_Bot` directory.

**Step 2: Open VS Code Terminal**
1. Click **Terminal > New Terminal** from the top menu.
2. Ensure you are inside the `Voice_Bot` directory.

**Step 3: Create and Activate Virtual Environment**
Run the following commands in the terminal:
```powershell
python -m venv venv
.\venv\Scripts\activate
```
*(You will see `(venv)` appear on the left side of your terminal line).*

**Step 4: Install Requirements**
```powershell
pip install -r requirements.txt
```

**Step 5: Run the Server**
With the virtual environment activated, start the application:
```powershell
python app.py
```
*Note: The first time you run this, it will download the AI models (~2GB). Wait until you see `Model loaded successfully`.*

**Step 6: Open the Application**
`CTRL + Click` on the local link provided in the terminal, or manually open your browser and navigate to:
```
http://localhost:5000
```

## 6. Usage Instructions
1. **Select Voice Profile:** Choose a voice from the dropdown.
2. **Select Language & Speed:** Choose your desired output language and speaking speed.
3. **Input Text:** Type or paste your text. Use proper punctuation.
4. **Generate:** Click the "Generate Speech" button.
5. **Playback & Download:** Listen to the result and download it instantly.

---
*© 2026 Data Flow. All rights reserved.*
