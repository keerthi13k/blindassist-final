import pytesseract
import cv2
import numpy as np
from PIL import Image


def preprocess_for_ocr(img_array):
    if len(img_array.shape) == 3:
        gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    else:
        gray = img_array.copy()

    h, w = gray.shape
    if w < 1500:
        scale = 1500 / w
        gray = cv2.resize(gray, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)

    gray = cv2.fastNlMeansDenoising(gray, h=20)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    gray = clahe.apply(gray)
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return thresh


def read_text_from_image(img_array):
    try:
        preprocessed = preprocess_for_ocr(img_array)
        pil_img = Image.fromarray(preprocessed)

        best_text = ""
        for cfg in ["--psm 6 --oem 3", "--psm 3 --oem 3", "--psm 11 --oem 3"]:
            try:
                t = pytesseract.image_to_string(pil_img, lang="eng", config=cfg).strip()
                if len(t) > len(best_text):
                    best_text = t
            except Exception:
                pass

        tamil_text = ""
        try:
            tamil_text = pytesseract.image_to_string(
                pil_img, lang="tam", config="--psm 6 --oem 3"
            ).strip()
        except Exception:
            pass

        best_text = _clean(best_text)
        tamil_text = _clean(tamil_text)

        combined = best_text
        if tamil_text and tamil_text not in best_text:
            combined += ("\n" + tamil_text if combined else tamil_text)

        return {
            "text": combined.strip(),
            "english": best_text,
            "tamil": tamil_text,
            "success": bool(combined.strip())
        }
    except Exception as e:
        return {"text": "", "english": "", "tamil": "", "success": False}


def read_text_clean_for_medicine(img_array):
    """
    Special OCR mode for medicine labels.
    Tries many aggressive preprocessings and returns ALL extracted text combined.
    """
    h0, w0 = img_array.shape[:2]
    all_text = ""

    versions = _get_medicine_preprocessed(img_array)
    for name, pil_img in versions:
        for cfg in ["--psm 6 --oem 3", "--psm 11 --oem 3", "--psm 3 --oem 3"]:
            try:
                t = pytesseract.image_to_string(pil_img, lang="eng", config=cfg).strip()
                if t:
                    all_text += " " + t
            except Exception:
                pass

    return _clean_for_medicine(all_text)


def _get_medicine_preprocessed(img_array):
    results = []
    # Upscale aggressively
    big = cv2.resize(img_array, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
    gray = cv2.cvtColor(big, cv2.COLOR_RGB2GRAY)

    results.append(("gray", Image.fromarray(gray)))

    _, otsu = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    results.append(("otsu", Image.fromarray(otsu)))
    results.append(("inv_otsu", Image.fromarray(cv2.bitwise_not(otsu))))

    clahe = cv2.createCLAHE(clipLimit=4.0, tileGridSize=(8, 8))
    results.append(("clahe", Image.fromarray(clahe.apply(gray))))

    kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
    sharp = cv2.filter2D(gray, -1, kernel)
    results.append(("sharp", Image.fromarray(sharp)))

    # Crops — medicine name is usually top 1/3 or center
    h, w = gray.shape
    for name, crop in [
        ("top_third", gray[0:h//3, :]),
        ("top_half", gray[0:h//2, :]),
        ("center", gray[h//4:3*h//4, w//6:5*w//6]),
    ]:
        if crop.size > 0:
            up = cv2.resize(crop, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
            results.append((name, Image.fromarray(up)))

    return results


def _clean(text):
    if not text:
        return ""
    lines = [l.strip() for l in text.split("\n") if len(l.strip()) > 2]
    return "\n".join(lines)


def _clean_for_medicine(text):
    """Extract only clean alphabetic words likely to be medicine names"""
    import re
    if not text:
        return ""
    # Keep only words that are mostly alphabetic (medicine names)
    words = re.findall(r'[A-Za-z]{3,}', text)
    return " ".join(words).lower()


def translate_to_tamil(text):
    """
    Translate English text to Tamil using a free API.
    Falls back gracefully if no internet.
    """
    if not text or not text.strip():
        return ""
    try:
        import urllib.request
        import urllib.parse
        import json

        # Use MyMemory free translation API (no key needed)
        query = urllib.parse.quote(text[:500])
        url = f"https://api.mymemory.translated.net/get?q={query}&langpair=en|ta"

        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=5) as response:
            data = json.loads(response.read().decode())
            translated = data.get("responseData", {}).get("translatedText", "")
            if translated and translated != text:
                return translated
    except Exception as e:
        print(f"Translation failed: {e}")
    return ""
