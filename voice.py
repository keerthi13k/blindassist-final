import os
import hashlib
import tempfile
import base64


def speak_tamil(text):
    return _generate_speech(text, lang="ta")


def speak_english(text):
    return _generate_speech(text, lang="en")


def _generate_speech(text, lang="ta"):
    if not text or not text.strip():
        return None, None
    try:
        from gtts import gTTS
        text_hash = hashlib.md5(f"{lang}:{text}".encode()).hexdigest()[:12]
        audio_dir = os.path.join(tempfile.gettempdir(), "blindassist_audio")
        os.makedirs(audio_dir, exist_ok=True)
        audio_path = os.path.join(audio_dir, f"speech_{text_hash}.mp3")
        if not os.path.exists(audio_path):
            tts = gTTS(text=text[:500], lang=lang, slow=False)
            tts.save(audio_path)
        with open(audio_path, "rb") as f:
            audio_bytes = f.read()
        audio_b64 = base64.b64encode(audio_bytes).decode()
        return audio_path, audio_b64
    except Exception as e:
        print(f"TTS error ({lang}): {e}")
        return None, None


def autoplay_audio_html(audio_b64):
    """Returns HTML that autoplays audio in Streamlit"""
    if not audio_b64:
        return ""
    return f"""
    <audio autoplay controls style="width:100%;margin-top:0.5rem;border-radius:8px;">
        <source src="data:audio/mp3;base64,{audio_b64}" type="audio/mp3">
    </audio>
    """
