<div align="center">

# 🧠 EmoSense
### An AI-Powered Emotion-Aware Conversational Agent

[![HuggingFace](https://img.shields.io/badge/🤗%20Live%20Demo-HuggingFace%20Spaces-orange)](https://huggingface.co/spaces/sloth78/emosense-chatbot)
[![Python](https://img.shields.io/badge/Python-3.10+-blue)](https://python.org)
[![Gradio](https://img.shields.io/badge/UI-Gradio-purple)](https://gradio.app)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

*Powered by RoBERTa · LLaMA 3.3 · GoEmotions Dataset*

**[🚀 Try Live Demo](https://huggingface.co/spaces/sloth78/emosense-chatbot)**

</div>

---

## 📌 About

**EmoSense** is an emotion-aware chatbot that detects the user's emotional state in real-time and responds with empathetic, personalized replies. Unlike rule-based systems like EMOBOT, EmoSense uses state-of-the-art deep learning models and supports **Hinglish (Hindi + English)** — making it accessible to Indian users.

---

## ✨ Key Features

- 🎯 **89.32% Accuracy** on 6 core emotions
- 🌐 **Hinglish Support** — Hindi + English code-mix detection
- 🎤 **Voice Input** — Speak instead of typing
- 🔊 **Voice Output** — Bot responds in audio
- 🤖 **LLaMA 3.3 70B** — Smart, context-aware responses
- 💬 **Chat History** — Full conversation memory
- ☁️ **Deployed** on Hugging Face Spaces (free & public)

---

## 📊 Model Performance

| Emotion | Precision | Recall | F1-Score |
|---------|-----------|--------|----------|
| Joy | 1.00 | 0.97 | **0.98** |
| Sadness | 0.86 | 0.94 | **0.90** |
| Anger | 0.90 | 0.85 | **0.88** |
| Fear | 0.86 | 0.89 | **0.88** |
| Surprise | 0.89 | 0.90 | **0.89** |
| Disgust | 0.79 | 0.76 | **0.78** |
| **Overall** | **0.89** | **0.89** | **0.89** |

### vs EMOBOT (Baseline)

| System | Emotions | Accuracy | Hinglish | Voice |
|--------|----------|----------|----------|-------|
| EMOBOT | 6 | 60–65% | ❌ | ❌ |
| **EmoSense** | **6** | **89.32%** | **✅** | **✅** |

---

## 🛠️ Tech Stack

```
📦 EmoSense
├── 🧠 Model        → RoBERTa-base (SamLowe/roberta-base-go_emotions)
├── 📊 Dataset      → GoEmotions (Google, 58K samples)
├── 🤖 LLM          → LLaMA 3.3 70B via Groq API
├── 🌐 Translation  → GoogleTranslator (deep-translator)
├── 🔍 Lang Detect  → LangDetect + Custom Hinglish Lexicon
├── 🎤 Voice Input  → Google Speech Recognition
├── 🔊 Voice Output → gTTS (Google Text-to-Speech)
├── 🖥️ UI           → Gradio
└── ☁️ Deploy       → Hugging Face Spaces
```

---

## 🔄 System Pipeline

```
User Input (Text/Voice)
        ↓
Google Speech Recognition
        ↓
Language Detection (Hinglish/English)
        ↓
Neural Translation → English
        ↓
RoBERTa Emotion Classification
        ↓
LLaMA 3.3 Response Generation
        ↓
gTTS Voice Synthesis
        ↓
User Output (Text + Audio)
```

---

## 🚀 Run Locally

```bash
# 1. Clone karo
git clone https://github.com/sloth78/emosense-chatbot
cd emosense-chatbot

# 2. Install dependencies
pip install -r requirements.txt

# 3. Groq API key set karo
export GROQ_API_KEY="your_groq_api_key_here"

# 4. Run karo
python app.py
```

---

## 📁 Project Structure

```
emosense-chatbot/
├── app.py              # Main application
├── requirements.txt    # Dependencies
└── README.md           # This file
```

---

## 📦 Requirements

```
gradio
transformers
torch
gtts
langdetect
deep-translator
SpeechRecognition
requests
```

---

## 📸 Screenshots

### Home Interface
![Home](<img width="2097" height="1164" alt="Screenshot 2026-04-27 162344" src="https://github.com/user-attachments/assets/e4459000-fa6c-401d-8fac-88cc81c90e5b" />
)

### English Conversation
![English](<img width="1011" height="851" alt="Screenshot 2026-04-27 163221" src="https://github.com/user-attachments/assets/6b962e2f-ca0d-419f-a54d-91b7cfdc4320" />
)

### Hinglish Support
![Hinglish](<img width="1232" height="1061" alt="Screenshot 2026-04-27 163311" src="https://github.com/user-attachments/assets/5add89df-3798-4a07-8756-4933b27406fc" />
)

### Voice Response
![Voice](<img width="1862" height="1132" alt="Screenshot 2026-04-27 163352" src="https://github.com/user-attachments/assets/807b01e7-bf72-4411-a9f9-58728b1a06b1" />
)

---

## 🆚 Why EmoSense?

> *"Existing emotion-aware chatbots like EMOBOT are rule-based, English-only, and give fixed responses. EmoSense uses deep learning, supports Hinglish, and generates personalized responses using LLaMA 3.3 — making it significantly more capable and accessible."*

---

## 🔮 Future Scope

- [ ] Support for regional languages (Tamil, Telugu, Bengali)
- [ ] Facial expression detection
- [ ] Fine-tune on dedicated Hinglish dataset
- [ ] Crisis detection module
- [ ] Mobile app (Android/iOS)

---

## 👨‍💻 Author

**Manish Maheshwari**
- HuggingFace: [@sloth78](https://huggingface.co/sloth78)
- GitHub: [@sloth78](https://github.com/sloth78)

---

## 📄 License

MIT License — feel free to use and modify!

---

<div align="center">

**⭐ Star this repo if you found it helpful!**

[![Live Demo](https://img.shields.io/badge/🚀%20Try%20EmoSense-Live%20Demo-orange?style=for-the-badge)](https://huggingface.co/spaces/sloth78/emosense-chatbot)

</div>
