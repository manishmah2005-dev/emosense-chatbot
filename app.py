import gradio as gr
from gtts import gTTS
from langdetect import detect
from deep_translator import GoogleTranslator
from transformers import pipeline
import tempfile
import speech_recognition as sr
import requests
import os

GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")

classifier = pipeline(
    "text-classification",
    model="SamLowe/roberta-base-go_emotions",
    top_k=3
)

HINGLISH_WORDS = [
    "hai", "hain", "tha", "thi", "nahi", "nhi", "kya", "kro", "karo",
    "mera", "meri", "mujhe", "mereko", "maine", "main", "mai", "hum",
    "aap", "tum", "yrr", "yaar", "bhai", "bol", "bata", "dekh",
    "achha", "accha", "theek", "thik", "bilkul", "bahut", "bohot",
    "rona", "hasna", "gussa", "dard", "dukh", "khushi", "dar",
    "lag", "laga", "raha", "rhi", "rhe", "gaya", "hua", "hui",
    "chata", "chahta", "chahiye", "wala", "wali", "wale", "toh",
    "phir", "ab", "aur", "lekin", "par", "pe", "se", "ko", "ka", "ki",
    "marna", "jeena", "samajh", "pata", "pta", "sach", "jhooth"
]

def detect_language(text):
    text_lower = text.lower()
    words = text_lower.split()
    hinglish_count = sum(1 for word in words if word in HINGLISH_WORDS)
    if hinglish_count >= 1:
        return "hi"
    try:
        lang = detect(text)
        return "hi" if lang in ["hi", "ur"] else "en"
    except:
        return "en"

def translate_to_english(text):
    try:
        return GoogleTranslator(source="auto", target="en").translate(text)
    except:
        return text

emotion_map = {
    "joy": "joy", "excitement": "joy", "amusement": "joy",
    "optimism": "joy", "gratitude": "joy", "love": "joy",
    "sadness": "sadness", "grief": "sadness",
    "disappointment": "sadness", "remorse": "sadness",
    "anger": "anger", "annoyance": "anger", "disapproval": "anger",
    "fear": "fear", "nervousness": "fear",
    "surprise": "surprise", "realization": "surprise",
    "disgust": "disgust",
}

def detect_emotion(text):
    result = classifier(text)
    pred_emotion = result[0][0]["label"]
    score = result[0][0]["score"]
    mapped = emotion_map.get(pred_emotion, "neutral")
    return mapped, pred_emotion, score

def get_groq_response(user_message, emotion, chat_history, lang):
    if lang == "hi":
        lang_instruction = """Reply in Hinglish (Roman Hindi + English mix).
Example: "Yaar, sun - ye jo feel ho raha hai, bilkul normal hai. Kya hua exactly? Bata mujhe, main hoon na tere saath!"
Be warm like a close desi friend."""
    else:
        lang_instruction = "Reply in English. Be warm and empathetic like a close friend."

    system_prompt = f"""You are EmoSense, an empathetic AI emotional support chatbot.
Detected emotion: {emotion}
Rules:
- First acknowledge feelings, then give advice
- Ask follow-up questions to understand better
- Give personalized responses based on what user ACTUALLY said
- NEVER give generic or repeated responses
- Keep it short: 2-3 sentences only
- {lang_instruction}"""

    messages = [{"role": "system", "content": system_prompt}]
    for msg in chat_history:
        if msg["role"] in ["user", "assistant"]:
            messages.append({"role": msg["role"], "content": msg["content"]})
    messages.append({"role": "user", "content": user_message})

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {GROQ_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama-3.3-70b-versatile",
                "messages": messages,
                "max_tokens": 200
            }
        )
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Sorry, something went wrong: {str(e)}"

def text_to_speech(text, lang="en"):
    clean = "".join(c for c in text if c.isalnum() or c in " .,!?-'\n")
    tts = gTTS(text=clean[:500], lang="hi" if lang == "hi" else "en", slow=False)
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    tts.save(tmp.name)
    return tmp.name

def emotion_chat(audio, text_input, history):
    history = history or []
    user_text = ""

    if audio is not None:
        r = sr.Recognizer()
        with sr.AudioFile(audio) as source:
            audio_data = r.record(source)
        try:
            try:
                user_text = r.recognize_google(audio_data, language="hi-IN")
            except:
                user_text = r.recognize_google(audio_data, language="en-IN")
        except:
            user_text = ""

    if not user_text and text_input:
        user_text = text_input

    if not user_text.strip():
        return history, history, None

    lang = detect_language(user_text)
    english_text = translate_to_english(user_text)
    mapped_emotion, pred_emotion, score = detect_emotion(english_text)

    bot_response_text = get_groq_response(user_text, mapped_emotion, history, lang)
    bot_response = f"{bot_response_text}\n\n_(Detected: {pred_emotion} - {score:.0%} confidence)_"

    history.append({"role": "user", "content": user_text})
    history.append({"role": "assistant", "content": bot_response})

    audio_path = text_to_speech(bot_response_text, lang=lang)
    return history, history, audio_path

with gr.Blocks(title="EmoSense") as demo:
    gr.Markdown("""
    # 🧠 EmoSense
    ### An AI-Powered Emotion-Aware Conversational Agent
    *Powered by RoBERTa · LLaMA 3.3 · GoEmotions Dataset*
    """)

    with gr.Row():
        with gr.Column(scale=2):
            chatbot = gr.Chatbot(
                height=450,
                label="Conversation",
                avatar_images=("👤", "🤖")
            )
            state = gr.State([])
            with gr.Row():
                text_input = gr.Textbox(
                    placeholder="Share how you are feeling...",
                    label="", scale=4, container=False
                )
                submit_btn = gr.Button("Send ➤", variant="primary", scale=1)
            clear_btn = gr.Button("Clear Conversation", variant="secondary", size="sm")

        with gr.Column(scale=1):
            gr.Markdown("### 🎤 Voice Input")
            audio_input = gr.Audio(
                sources=["microphone"],
                type="filepath",
                label="Record your message"
            )
            gr.Markdown("### 🔊 Voice Response")
            audio_output = gr.Audio(label="Bot Response", autoplay=True)
            gr.Markdown("""
            ---
            ### 📊 Model Info
            - **Model:** RoBERTa-base
            - **Dataset:** GoEmotions (58k samples)
            - **Accuracy:** 89.32%
            - **F1 Score:** 89.30%
            - **Emotions:** 6 core emotions
            """)

    submit_btn.click(emotion_chat, inputs=[audio_input, text_input, state], outputs=[chatbot, state, audio_output])
    text_input.submit(emotion_chat, inputs=[audio_input, text_input, state], outputs=[chatbot, state, audio_output])
    clear_btn.click(lambda: ([], [], None), outputs=[chatbot, state, audio_output])

demo.launch()