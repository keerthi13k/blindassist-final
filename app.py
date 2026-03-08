import streamlit as st
import cv2
import numpy as np
from PIL import Image
import time
import os
from object_detect import detect_objects
from ocr_reader import read_text_from_image
from currency import detect_currency
from obstacle_warn import estimate_obstacle
from voice import speak_tamil, speak_english, autoplay_audio_html
from medicine_db import check_medicine

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="BlindAssist AI",
    page_icon="👁️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Noto+Sans+Tamil:wght@400;600&display=swap');

* { font-family: 'Space Grotesk', sans-serif; }

html, body, [data-testid="stAppViewContainer"] {
    background: #0a0a0f;
    color: #e8e8f0;
}

[data-testid="stSidebar"] {
    background: #12121a !important;
    border-right: 1px solid #2a2a3a;
}

.main-header {
    text-align: center;
    padding: 2rem 0 1rem;
}

.main-header h1 {
    font-size: 3.2rem;
    font-weight: 700;
    background: linear-gradient(135deg, #7c3aed, #06b6d4, #10b981);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: -1px;
    margin: 0;
}

.main-header p {
    color: #6b7280;
    font-size: 1.1rem;
    margin-top: 0.4rem;
    font-weight: 300;
}

.tamil-sub {
    font-family: 'Noto Sans Tamil', sans-serif;
    color: #7c3aed;
    font-size: 1rem;
    margin-top: 0.2rem;
}

.feature-card {
    background: #16161f;
    border: 1px solid #2a2a3a;
    border-radius: 16px;
    padding: 1.5rem;
    margin: 0.5rem 0;
    transition: all 0.3s ease;
}

.feature-card:hover {
    border-color: #7c3aed;
    box-shadow: 0 0 20px rgba(124, 58, 237, 0.15);
}

.result-box {
    background: linear-gradient(135deg, #1a1a2e, #16213e);
    border: 1px solid #7c3aed;
    border-radius: 16px;
    padding: 1.5rem;
    margin: 1rem 0;
}

.result-box h3 {
    color: #7c3aed;
    margin: 0 0 0.5rem;
    font-size: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 2px;
}

.result-text {
    font-size: 1.3rem;
    font-weight: 500;
    color: #e8e8f0;
    line-height: 1.6;
}

.tamil-text {
    font-family: 'Noto Sans Tamil', sans-serif;
    font-size: 1.1rem;
    color: #06b6d4;
    margin-top: 0.5rem;
}

.warning-box {
    background: linear-gradient(135deg, #2d1515, #3d1a1a);
    border: 1px solid #ef4444;
    border-radius: 16px;
    padding: 1.2rem 1.5rem;
    margin: 1rem 0;
}

.safe-box {
    background: linear-gradient(135deg, #0f2d1a, #0a3320);
    border: 1px solid #10b981;
    border-radius: 16px;
    padding: 1.2rem 1.5rem;
    margin: 1rem 0;
}

.stat-pill {
    display: inline-block;
    background: #1e1e2e;
    border: 1px solid #3a3a4a;
    border-radius: 50px;
    padding: 0.3rem 1rem;
    font-size: 0.85rem;
    color: #9ca3af;
    margin: 0.2rem;
}

.mode-btn {
    background: #1e1e2e;
    border: 2px solid #2a2a3a;
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
    cursor: pointer;
    transition: all 0.2s;
}

.stButton > button {
    background: linear-gradient(135deg, #7c3aed, #6d28d9);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 0.7rem 2rem;
    font-weight: 600;
    font-size: 1rem;
    width: 100%;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #8b5cf6, #7c3aed);
    box-shadow: 0 4px 20px rgba(124, 58, 237, 0.4);
    transform: translateY(-1px);
}

[data-testid="stFileUploader"] {
    background: #16161f;
    border: 2px dashed #2a2a3a;
    border-radius: 16px;
    padding: 1rem;
}

.stSelectbox > div > div {
    background: #16161f !important;
    border-color: #2a2a3a !important;
    color: #e8e8f0 !important;
}

.divider {
    border: none;
    border-top: 1px solid #2a2a3a;
    margin: 1.5rem 0;
}

.impact-stat {
    text-align: center;
    padding: 1rem;
}

.impact-stat .number {
    font-size: 2.5rem;
    font-weight: 700;
    color: #7c3aed;
}

.impact-stat .label {
    font-size: 0.85rem;
    color: #6b7280;
    margin-top: 0.2rem;
}

.audio-indicator {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    background: #1a2a1a;
    border: 1px solid #10b981;
    border-radius: 50px;
    padding: 0.4rem 1rem;
    font-size: 0.85rem;
    color: #10b981;
}
</style>
""", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <h1>👁️ BlindAssist AI</h1>
    <p>Empowering the visually impaired with real-time Tamil AI assistance</p>
    <p class="tamil-sub">பார்வையற்றோருக்கான AI உதவியாளர்</p>
</div>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🎛️ Settings")
    language = st.selectbox("Voice Language", ["Tamil", "English", "Both"])
    voice_speed = st.slider("Voice Speed", 0.5, 2.0, 1.0, 0.1)
    confidence_threshold = st.slider("Detection Confidence", 0.3, 0.9, 0.5, 0.05)

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown("### 📊 Impact Stats")
    st.markdown("""
    <div class="impact-stat">
        <div class="number">15M+</div>
        <div class="label">Visually impaired in India</div>
    </div>
    <div class="impact-stat">
        <div class="number">₹0</div>
        <div class="label">Cost to use BlindAssist</div>
    </div>
    <div class="impact-stat">
        <div class="number">2sec</div>
        <div class="label">Average response time</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown("### ℹ️ About")
    st.markdown("""
    <p style='color:#6b7280;font-size:0.85rem;line-height:1.6'>
    BlindAssist uses computer vision and NLP to help visually impaired individuals 
    navigate daily life — completely free and offline capable.
    </p>
    """, unsafe_allow_html=True)

# ── Mode Selection ────────────────────────────────────────────────────────────
st.markdown("## 🧭 Choose a Mode")

mode = st.selectbox(
    "What do you need help with?",
    [
        "🔍 Object & Scene Detection",
        "📖 Text Reader (OCR)",
        "💰 Currency Identifier",
        "⚠️ Obstacle Warning",
        "💊 Medicine Safety Checker",
    ],
    label_visibility="collapsed"
)

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── File Upload ───────────────────────────────────────────────────────────────
col1, col2 = st.columns([1.2, 1])

with col1:
    st.markdown("### 📸 Upload Image")
    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["jpg", "jpeg", "png", "webp"],
        label_visibility="collapsed"
    )

    use_camera = st.toggle("📷 Use Live Camera Instead")

    if use_camera:
        camera_image = st.camera_input("Take a photo", label_visibility="collapsed")
        if camera_image:
            uploaded_file = camera_image

with col2:
    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Input Image", use_column_width=True)

# ── Process ───────────────────────────────────────────────────────────────────
if uploaded_file:
    image = Image.open(uploaded_file)
    img_array = np.array(image)

    st.markdown("<hr class='divider'>", unsafe_allow_html=True)
    st.markdown("### 🧠 AI Analysis")

    with st.spinner("Analyzing image..."):
        time.sleep(0.5)  # slight delay for UX

        # ── Object Detection ──────────────────────────────────────────────
        if mode == "🔍 Object & Scene Detection":
            results = detect_objects(img_array, confidence_threshold)

            if results["objects"]:
                st.markdown(f"""
                <div class="result-box">
                    <h3>🔍 Detected Objects</h3>
                    <div class="result-text">{results['english_description']}</div>
                    <div class="tamil-text">🔊 {results['tamil_description']}</div>
                </div>
                """, unsafe_allow_html=True)

                # Annotated image
                if results.get("annotated_image") is not None:
                    st.image(results["annotated_image"], caption="Detection Result", use_column_width=True)

                # Object pills
                st.markdown("**Objects found:**")
                pills_html = "".join([f'<span class="stat-pill">✓ {obj}</span>' for obj in results["objects"]])
                st.markdown(pills_html, unsafe_allow_html=True)

                # Voice output
                _, audio_b64 = speak_tamil(results["tamil_description"])
                if audio_b64:
                    st.markdown('<div class="audio-indicator">🔊 Tamil Voice Output</div>', unsafe_allow_html=True)
                    st.markdown(autoplay_audio_html(audio_b64), unsafe_allow_html=True)
            else:
                st.markdown('<div class="warning-box">⚠️ No objects detected clearly. Try a clearer image.</div>', unsafe_allow_html=True)

        # ── OCR ──────────────────────────────────────────────────────────
        elif mode == "📖 Text Reader (OCR)":
            results = read_text_from_image(img_array)

            if results["text"].strip():
                st.markdown(f"""
                <div class="result-box">
                    <h3>📖 Text Found</h3>
                    <div class="result-text">{results['text']}</div>
                </div>
                """, unsafe_allow_html=True)

                _, audio_b64 = speak_english(results["text"])
                if audio_b64:
                    st.markdown('<div class="audio-indicator">🔊 Reading text aloud (English)</div>', unsafe_allow_html=True)
                    st.markdown(autoplay_audio_html(audio_b64), unsafe_allow_html=True)

                # Tamil translation
                with st.spinner("Translating to Tamil..."):
                    from ocr_reader import translate_to_tamil
                    tamil_translation = translate_to_tamil(results["english"])

                if tamil_translation:
                    st.markdown(f"""
                    <div class="result-box" style='border-color:#7c3aed;margin-top:0.8rem'>
                        <h3>🌐 Tamil Translation / தமிழ் மொழிபெயர்ப்பு</h3>
                        <div class="tamil-text" style='font-size:1.2rem;color:#e8e8f0'>
                            {tamil_translation}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    _, tamil_audio = speak_tamil(tamil_translation)
                    if tamil_audio:
                        st.markdown('<div class="audio-indicator">🔊 Tamil Voice</div>', unsafe_allow_html=True)
                        st.markdown(autoplay_audio_html(tamil_audio), unsafe_allow_html=True)
                else:
                    st.markdown("<div style='color:#6b7280;font-size:0.85rem;margin-top:0.5rem'>⚠️ Translation needs internet connection.</div>", unsafe_allow_html=True)
            else:
                st.markdown('<div class="warning-box">⚠️ No readable text found. Try a clearer image with better lighting.</div>', unsafe_allow_html=True)

        # ── Currency ──────────────────────────────────────────────────────
        elif mode == "💰 Currency Identifier":
            results = detect_currency(img_array)

            if results["detected"]:
                st.markdown(f"""
                <div class="safe-box">
                    <h3 style='color:#10b981;margin:0 0 0.5rem;font-size:0.85rem;text-transform:uppercase;letter-spacing:2px'>💰 Currency Detected</h3>
                    <div class="result-text">{results['english']}</div>
                    <div class="tamil-text">🔊 {results['tamil']}</div>
                </div>
                """, unsafe_allow_html=True)

                _, audio_b64 = speak_tamil(results["tamil"])
                if audio_b64:
                    st.markdown(autoplay_audio_html(audio_b64), unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="result-box">
                    <h3>💰 Currency Result</h3>
                    <div class="result-text">{results['english']}</div>
                </div>
                """, unsafe_allow_html=True)

        # ── Obstacle Warning ──────────────────────────────────────────────
        elif mode == "⚠️ Obstacle Warning":
            results = estimate_obstacle(img_array)

            # Main alert box
            box_class = "warning-box" if results["danger"] else "safe-box"
            st.markdown(f"""
            <div class="{box_class}">
                <div class="result-text" style="white-space:pre-line">{results['english']}</div>
                <div class="tamil-text" style="margin-top:0.5rem">🔊 {results['tamil']}</div>
            </div>
            """, unsafe_allow_html=True)

            # Annotated image with bounding boxes
            if results.get("annotated_image") is not None:
                st.image(results["annotated_image"],
                         caption="🗺️ Obstacle Map — Red=Danger | Orange=Caution | Blue=Nearby | Green=Far",
                         use_column_width=True)

            # Object table
            if results.get("summary"):
                st.markdown("### 📋 All Detected Objects")
                danger_colors = {
                    "HIGH":   ("#ef4444", "🚨"),
                    "MEDIUM": ("#f97316", "⚠️"),
                    "LOW":    ("#06b6d4", "ℹ️"),
                    "SAFE":   ("#10b981", "✅"),
                }
                for obj in results["summary"]:
                    color, icon = danger_colors.get(obj["danger"], ("#9ca3af", "•"))
                    st.markdown(f"""
                    <div style='background:#16161f;border:1px solid {color};border-radius:10px;
                                padding:0.7rem 1rem;margin:0.3rem 0;display:flex;
                                justify-content:space-between;align-items:center'>
                        <span style='font-size:1.1rem'>{icon} <strong style='color:#e8e8f0'>{obj['label']}</strong>
                            <span style='color:#9ca3af;font-size:0.85rem'> — {obj['tamil']}</span>
                        </span>
                        <span>
                            <span style='background:{color}22;color:{color};border-radius:50px;
                                         padding:0.2rem 0.7rem;font-size:0.8rem;font-weight:600'>
                                {obj['proximity']}
                            </span>
                            <span style='color:#6b7280;font-size:0.8rem;margin-left:0.5rem'>
                                {obj['position']}
                            </span>
                        </span>
                    </div>
                    """, unsafe_allow_html=True)

            _, audio_b64 = speak_tamil(results["tamil"])
            if audio_b64:
                st.markdown(autoplay_audio_html(audio_b64), unsafe_allow_html=True)

        # ── Medicine ──────────────────────────────────────────────────────
        elif mode == "💊 Medicine Safety Checker":
            from medicine_db import check_medicine_from_image, check_medicine

            # Manual override — always visible
            st.markdown("#### 💬 Or type medicine name directly:")
            manual_input = st.text_input(
                "Medicine name",
                placeholder="e.g. Dolo, Crocin, Paracetamol, Cetirizine, Allegra...",
                label_visibility="collapsed",
                key="med_manual"
            )

            if manual_input.strip():
                med_result = check_medicine(manual_input.strip().lower())
            else:
                med_result = check_medicine_from_image(img_array)

            ocr_result = {"text": med_result.get("raw_text", "")}

            if med_result["found"]:
                safety_color = "#10b981" if med_result["safe"] else "#ef4444"
                safety_class = "safe-box" if med_result["safe"] else "warning-box"
                safety_icon = "✅" if med_result["safe"] else "⚠️"

                # Header
                st.markdown(f"""
                <div class="{safety_class}">
                    <h3 style='color:{safety_color};margin:0 0 0.3rem;font-size:0.85rem;
                               text-transform:uppercase;letter-spacing:2px'>
                        💊 Medicine Identified
                    </h3>
                    <div style='font-size:1.4rem;font-weight:700;color:#e8e8f0;margin-bottom:0.3rem'>
                        {safety_icon} {med_result["name"]}
                    </div>
                    <div class="result-text" style='font-size:1rem'>{med_result["english"]}</div>
                    <div class="tamil-text">🔊 {med_result["tamil"]}</div>
                </div>
                """, unsafe_allow_html=True)

                # Voice
                voice_text = f"{med_result['name']}. {med_result['tamil']}"
                if med_result.get("dosage"):
                    voice_text += f". அளவு: {med_result['dosage']}"
                _, audio_b64 = speak_tamil(voice_text)
                if audio_b64:
                    st.markdown(autoplay_audio_html(audio_b64), unsafe_allow_html=True)

                # Info cards
                if med_result.get("uses"):
                    st.markdown(f"""
                    <div class="feature-card" style='margin-top:0.8rem'>
                        <div style='color:#06b6d4;font-size:0.8rem;text-transform:uppercase;
                                    letter-spacing:1px;margin-bottom:0.4rem'>🩺 Uses</div>
                        <div style='color:#e8e8f0'>{med_result['uses']}</div>
                    </div>
                    """, unsafe_allow_html=True)

                col1, col2 = st.columns(2)
                with col1:
                    if med_result.get("dosage"):
                        st.markdown(f"""
                        <div class="feature-card">
                            <div style='color:#10b981;font-size:0.8rem;text-transform:uppercase;
                                        letter-spacing:1px;margin-bottom:0.4rem'>💊 Dosage</div>
                            <div style='color:#e8e8f0;font-size:0.95rem'>{med_result['dosage']}</div>
                        </div>
                        """, unsafe_allow_html=True)
                with col2:
                    if med_result.get("max_dose"):
                        st.markdown(f"""
                        <div class="feature-card" style='border-color:#f97316'>
                            <div style='color:#f97316;font-size:0.8rem;text-transform:uppercase;
                                        letter-spacing:1px;margin-bottom:0.4rem'>⛔ Maximum Dose</div>
                            <div style='color:#e8e8f0;font-size:0.95rem'>{med_result['max_dose']}</div>
                        </div>
                        """, unsafe_allow_html=True)

                if med_result.get("warning"):
                    st.markdown(f"""
                    <div class="warning-box" style='margin-top:0.5rem'>
                        <div style='color:#ef4444;font-size:0.8rem;text-transform:uppercase;
                                    letter-spacing:1px;margin-bottom:0.4rem'>⚠️ Warning</div>
                        <div style='color:#fca5a5'>{med_result['warning']}</div>
                    </div>
                    """, unsafe_allow_html=True)

            else:
                st.markdown(f"""
                <div class="result-box">
                    <h3>💊 Medicine Not Found</h3>
                    <div class="result-text" style='white-space:pre-line'>{med_result['english']}</div>
                    <div class="tamil-text" style='margin-top:0.5rem'>{med_result['tamil']}</div>
                </div>
                """, unsafe_allow_html=True)
                if ocr_result.get("text"):
                    st.markdown(f"""
                    <div class='feature-card' style='margin-top:0.5rem'>
                        <div style='color:#6b7280;font-size:0.8rem;margin-bottom:0.3rem'>📝 Raw OCR Text Detected:</div>
                        <div style='color:#9ca3af;font-size:0.85rem;font-family:monospace'>
                            {ocr_result['text'][:300]}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

# ── Empty state ───────────────────────────────────────────────────────────────
else:
    st.markdown("""
    <div style='text-align:center;padding:3rem 0;color:#374151'>
        <div style='font-size:4rem'>📸</div>
        <div style='font-size:1.2rem;margin-top:1rem;color:#6b7280'>Upload an image or use your camera to get started</div>
        <div style='font-size:0.9rem;margin-top:0.5rem;color:#4b5563'>BlindAssist will describe what it sees in Tamil and English</div>
    </div>
    """, unsafe_allow_html=True)

    # Feature preview cards
    st.markdown("### ✨ What BlindAssist Can Do")
    cols = st.columns(3)
    features = [
        ("🔍", "Object Detection", "Identifies objects, people, and scenes around you in real time"),
        ("📖", "Text Reader", "Reads any text — signs, labels, books — aloud in your language"),
        ("💰", "Currency ID", "Instantly identifies Indian currency notes by denomination"),
        ("⚠️", "Obstacle Warning", "Detects objects dangerously close to you and alerts immediately"),
        ("💊", "Medicine Safety", "Reads medicine names and tells you dosage and safety info"),
        ("🗣️", "Tamil Voice", "All outputs spoken aloud in Tamil and English"),
    ]
    for i, (icon, title, desc) in enumerate(features):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="feature-card">
                <div style='font-size:2rem'>{icon}</div>
                <div style='font-weight:600;margin:0.5rem 0 0.3rem;color:#e8e8f0'>{title}</div>
                <div style='font-size:0.85rem;color:#6b7280;line-height:1.5'>{desc}</div>
            </div>
            """, unsafe_allow_html=True)
