# 👁️ BlindAssist AI
### Empowering 15 Million Visually Impaired Indians with Free, Tamil-Speaking AI

## 🌐 Live Demo

👉 https://blindassist.streamlit.app

Experience BlindAssist AI directly in your browser—no installation required.

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![TRL Level](https://img.shields.io/badge/TRL-Level%203-orange.svg)](#)

---

## 🎯 Problem Statement

**15 million Indians are visually impaired.** Existing assistive technology like Microsoft Seeing AI or Be My Eyes:
- ❌ Requires constant internet connection
- ❌ Works only in English — not Tamil, Hindi, or regional languages
- ❌ Costs money or depends on human volunteers
- ❌ Not built for India-specific needs (Indian currency, Tamil text)

**BlindAssist solves all of this — for free.**

---

## ✨ Features

| Feature | Description | Technology |
|---------|-------------|------------|
| 🔍 **Object Detection** | Identifies objects, people, furniture in real time | MobileNet SSD + OpenCV |
| 📖 **Text Reader (OCR)** | Reads signs, books, labels aloud | Tesseract OCR |
| 💰 **Currency Identifier** | Detects Indian currency denominations (₹10 to ₹2000) | Color analysis + OCR |
| ⚠️ **Obstacle Warning** | Warns about dangerously close objects | MiDaS depth estimation |
| 💊 **Medicine Safety** | Reads medicine labels and gives safety/dosage info | OCR + custom database |
| 🗣️ **Tamil Voice Output** | All results spoken aloud in Tamil and English | gTTS |

---

## 🚀 Quick Start

### Prerequisites
- Mac M1/M2/M3, Windows, or Linux
- Python 3.10+
- Tesseract OCR

### 1. Install Tesseract (Mac)
```bash
brew install tesseract tesseract-lang
```
For Windows and Linux, install Tesseract from the official installer or your package manager.

### 2. Clone and Setup
```bash
git clone https://github.com/keerthi13k/blindassist-final.git
cd blindassist-final
python3 -m venv venv
source venv/bin/activate      # macOS/Linux
# Windows:
venv\Scripts\activate

pip install -r requirements.txt
```

### 3. Run
```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser. That's it! 🎉

---

## 🏗️ Architecture

```
User Input (Image / Camera)
         │
         ▼
┌─────────────────────────────────┐
│         BlindAssist Core        │
│                                 │
│  ┌──────────┐  ┌─────────────┐  │
│  │ MobileNet│  │  Tesseract  │  │
│  │   SSD    │  │    OCR      │  │
│  └──────────┘  └─────────────┘  │
│  ┌──────────┐  ┌─────────────┐  │
│  │  MiDaS   │  │  Medicine   │  │
│  │  Depth   │  │  Database   │  │
│  └──────────┘  └─────────────┘  │
└─────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│      gTTS Voice Output          │
│   Tamil 🗣️  +  English 🗣️       │
└─────────────────────────────────┘
         │
         ▼
  User hears description
```

---

## 📁 Project Structure

```
blindassist/
├── app.py              # Main Streamlit UI
├── object_detect.py    # MobileNet SSD object detection
├── ocr_reader.py       # Tesseract OCR text extraction
├── currency.py         # Indian currency identification
├── obstacle_warn.py    # MiDaS depth-based obstacle warning
├── voice.py            # gTTS Tamil/English speech
├── medicine_db.py      # Medicine safety database
├── requirements.txt    # Python dependencies
└── README.md
```

---

## 🧪 TRL Level

This project operates at **TRL Level 3 (Proof of Concept)**:
- ✅ Core functions demonstrated in lab environment
- ✅ All 5 modules working on real images
- ✅ Tamil voice output verified
- ✅ No internet required after setup (except gTTS)

---

## 🌍 Social Impact

> *"In India, only 1% of visually impaired people have access to assistive technology. BlindAssist changes that."*

- 🎯 **Target users:** 15M+ visually impaired Indians
- 💰 **Cost:** ₹0 — completely free
- 🌐 **Language:** Tamil + English (expandable to all Indian languages)
- 📱 **Hardware:** Any laptop or smartphone

---

## 🔮 Future Roadmap

- [ ] Android app (offline, on-device)
- [ ] Support for Hindi, Telugu, Kannada, Malayalam
- [ ] Live video stream mode (not just images)
- [ ] Integration with Raspberry Pi for wearable device
- [ ] Government scheme eligibility checker
- [ ] Navigation assistance with GPS

---

## 👥 Team

Built with ❤️ for visually impaired Indians.

---

## 📄 License

MIT License — free to use, modify, and distribute.
