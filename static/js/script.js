document.addEventListener('DOMContentLoaded', () => {
    // Elements
    const textInput = document.getElementById('text-input');
    const charCount = document.getElementById('char-count');
    const wordCount = document.getElementById('word-count');
    const btnCopy = document.getElementById('btn-copy');
    const btnClear = document.getElementById('btn-clear');
    const form = document.getElementById('tts-form');
    const voiceSelect = document.getElementById('voice-select');
    const languageSelect = document.getElementById('language-select');
    const btnGenerate = document.getElementById('btn-generate');
    
    // Player Elements
    const emptyState = document.getElementById('empty-state');
    const loadingState = document.getElementById('loading-state');
    const activePlayer = document.getElementById('active-player');
    const audioPlayer = document.getElementById('audio-player');
    const btnDownload = document.getElementById('btn-download');
    const btnRegenerate = document.getElementById('btn-regenerate');
    
    // History
    const historyList = document.getElementById('history-list');
    let history = []; // Array of { id, text, voice, url, timestamp }

    // Toast Setup
    const toastEl = document.getElementById('notificationToast');
    const toast = new bootstrap.Toast(toastEl);
    const toastMessage = document.getElementById('toast-message');

    function showToast(message, type = 'primary') {
        toastMessage.textContent = message;
        toastEl.className = `toast align-items-center text-bg-${type} border-0`;
        toast.show();
    }

    // Input Counters
    textInput.addEventListener('input', () => {
        const text = textInput.value;
        charCount.textContent = text.length;
        
        // Word count calculation
        const words = text.trim() ? text.trim().split(/\s+/).length : 0;
        wordCount.textContent = words;
    });

    // Utility Buttons Logic
    btnCopy.addEventListener('click', () => {
        if (textInput.value) {
            navigator.clipboard.writeText(textInput.value)
                .then(() => showToast('Text copied to clipboard!', 'success'))
                .catch(() => showToast('Failed to copy text.', 'danger'));
        }
    });

    btnClear.addEventListener('click', () => {
        textInput.value = '';
        textInput.dispatchEvent(new Event('input')); // trigger counter updates
    });

    // Form Submission
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const text = textInput.value.trim();
        const voice = voiceSelect.value;
        const language = languageSelect.value;
        const speed = document.getElementById('speed-select') ? parseFloat(document.getElementById('speed-select').value) : 1.0;
        
        if (!text || !voice || !language) {
            showToast('Please provide text, voice, and language.', 'warning');
            return;
        }

        generateAudio(text, voice, language, speed);
    });

    btnRegenerate.addEventListener('click', () => {
        const text = textInput.value.trim();
        const voice = voiceSelect.value;
        const language = languageSelect.value;
        const speed = document.getElementById('speed-select') ? parseFloat(document.getElementById('speed-select').value) : 1.0;
        
        if (text && voice && language) {
            generateAudio(text, voice, language, speed);
        } else {
            showToast('Ensure text, voice, and language are set to regenerate.', 'warning');
        }
    });

    // Fetch Audio from Backend
    async function generateAudio(text, voice, language, speed) {
        // UI State: Loading
        btnGenerate.disabled = true;
        emptyState.classList.add('d-none');
        activePlayer.classList.add('d-none');
        loadingState.classList.remove('d-none');
        audioPlayer.pause();
        
        try {
            const response = await fetch('/generate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ text, voice, language, speed })
            });
            
            const data = await response.json();
            
            if (response.ok && data.success) {
                // UI State: Success
                const url = data.audio_url;
                
                audioPlayer.src = url;
                btnDownload.href = url;
                btnDownload.download = data.filename || 'generated_audio.wav';
                
                loadingState.classList.add('d-none');
                activePlayer.classList.remove('d-none');
                
                audioPlayer.play().catch(e => console.log('Autoplay blocked:', e));
                
                showToast('Audio generated successfully!', 'success');
                
                // Add successful generation to history
                addToHistory({
                    id: Date.now(),
                    text: text,
                    voice: voice,
                    language: language,
                    speed: speed,
                    url: url,
                    timestamp: new Date().toLocaleTimeString()
                });
                
            } else {
                throw new Error(data.error || 'Unknown error occurred.');
            }
            
        } catch (error) {
            // UI State: Error
            loadingState.classList.add('d-none');
            emptyState.classList.remove('d-none');
            showToast(error.message, 'danger');
        } finally {
            btnGenerate.disabled = false;
        }
    }

    // History Logic
    function addToHistory(item) {
        history.unshift(item); // add to top
        if (history.length > 10) history.pop(); // limit to 10
        renderHistory();
    }

    function renderHistory() {
        if (history.length === 0) {
            historyList.innerHTML = '<p class="text-secondary small fst-italic">No generations yet.</p>';
            return;
        }

        historyList.innerHTML = '';
        history.forEach(item => {
            const el = document.createElement('div');
            el.className = 'history-item d-flex justify-content-between align-items-center';
            el.innerHTML = `
                <div class="overflow-hidden me-2" style="max-width: 70%;">
                    <div class="fw-semibold small text-dark text-truncate">${item.text}</div>
                    <div class="text-secondary" style="font-size: 0.75rem;">
                        <i class="bi bi-person-fill"></i> ${item.voice} &bull; ${item.timestamp}
                    </div>
                </div>
                <button class="btn btn-sm btn-outline-primary rounded-circle play-history-btn" title="Load & Play">
                    <i class="bi bi-play-fill"></i>
                </button>
            `;
            
            const playBtn = el.querySelector('.play-history-btn');
            playBtn.addEventListener('click', () => {
                // Load this item back into the player and UI
                textInput.value = item.text;
                textInput.dispatchEvent(new Event('input'));
                
                // Safely restore dropdowns if they exist
                if (voiceSelect) voiceSelect.value = item.voice;
                if (languageSelect) languageSelect.value = item.language || 'en';
                const speedSelect = document.getElementById('speed-select');
                if (speedSelect && item.speed) speedSelect.value = item.speed;
                
                audioPlayer.src = item.url;
                btnDownload.href = item.url;
                
                emptyState.classList.add('d-none');
                loadingState.classList.add('d-none');
                activePlayer.classList.remove('d-none');
                
                audioPlayer.play().catch(e => console.log('Autoplay blocked:', e));
            });
            
            historyList.appendChild(el);
        });
    }
});
