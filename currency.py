import cv2
import numpy as np
from PIL import Image
import pytesseract
import re
import os

DENOMINATIONS = {
    "2000": {"tamil": "இரண்டாயிரம் ரூபாய் நோட்டு", "english": "This is a 2000 Rupee note"},
    "500":  {"tamil": "ஐந்நூறு ரூபாய் நோட்டு",    "english": "This is a 500 Rupee note"},
    "200":  {"tamil": "இருநூறு ரூபாய் நோட்டு",     "english": "This is a 200 Rupee note"},
    "100":  {"tamil": "நூறு ரூபாய் நோட்டு",        "english": "This is a 100 Rupee note"},
    "50":   {"tamil": "ஐம்பது ரூபாய் நோட்டு",      "english": "This is a 50 Rupee note"},
    "20":   {"tamil": "இருபது ரூபாய் நோட்டு",      "english": "This is a 20 Rupee note"},
    "10":   {"tamil": "பத்து ரூபாய் நோட்டு",       "english": "This is a 10 Rupee note"},
}

def detect_currency(img_array):
    """Try multiple OCR strategies. Only fall back to color as last resort."""

    # Resize for better OCR
    h, w = img_array.shape[:2]
    if w < 1200:
        scale = 1200 / w
        img_array = cv2.resize(img_array, None, fx=scale, fy=scale,
                               interpolation=cv2.INTER_CUBIC)

    # Run through all preprocessed versions
    preprocessed_images = _get_all_preprocessed(img_array)

    for name, pil_img in preprocessed_images:
        result = _try_ocr(pil_img, method_name=name)
        if result["detected"]:
            return result

    # Absolute last resort
    return {
        "detected": False,
        "english": "❌ Could not identify denomination.\n\nTips for better results:\n• Ensure the note is flat with no folds\n• Good lighting, no shadows\n• Note should fill most of the frame\n• Hold camera directly above the note",
        "tamil": "நோட்டை தெளிவாக படம் எடுங்கள். நல்ல வெளிச்சத்தில் மீண்டும் முயற்சிக்கவும்.",
    }


def _try_ocr(pil_img, method_name=""):
    """Try extracting denomination number from image using OCR."""
    configs = [
        r'--psm 6 --oem 3 -c tessedit_char_whitelist=0123456789',
        r'--psm 11 --oem 3 -c tessedit_char_whitelist=0123456789',
        r'--psm 3 --oem 3 -c tessedit_char_whitelist=0123456789',
        r'--psm 6 --oem 3',   # Without whitelist — catches ₹, Rs etc
        r'--psm 11 --oem 3',
    ]

    all_text = ""
    for cfg in configs:
        try:
            text = pytesseract.image_to_string(pil_img, config=cfg)
            all_text += " " + text
        except Exception:
            pass

    # Search for denomination in all extracted text
    # Check largest denominations first to avoid "10" matching inside "100"
    for denom in ["2000", "500", "200", "100", "50", "20", "10"]:
        # Use word boundary pattern
        pattern = r'(?<!\d)' + denom + r'(?!\d)'
        if re.search(pattern, all_text):
            d = DENOMINATIONS[denom]
            return {
                "detected": True,
                "denomination": denom,
                "english": d["english"],
                "tamil": d["tamil"],
                "method": f"OCR ({method_name})"
            }

    return {"detected": False}


def _get_all_preprocessed(img_array):
    """Return list of (name, PIL_image) tuples with different preprocessings."""
    results = []

    # 1. Original color
    results.append(("original", Image.fromarray(img_array)))

    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)

    # 2. Plain grayscale
    results.append(("gray", Image.fromarray(gray)))

    # 3. CLAHE enhanced
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(gray)
    results.append(("clahe", Image.fromarray(enhanced)))

    # 4. Otsu threshold
    _, otsu = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    results.append(("otsu", Image.fromarray(otsu)))

    # 5. Inverted Otsu (dark background notes)
    results.append(("inverted", Image.fromarray(cv2.bitwise_not(otsu))))

    # 6. Adaptive threshold
    adaptive = cv2.adaptiveThreshold(gray, 255,
                                     cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                     cv2.THRESH_BINARY, 15, 4)
    results.append(("adaptive", Image.fromarray(adaptive)))

    # 7. Sharpened
    kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
    sharpened = cv2.filter2D(gray, -1, kernel)
    results.append(("sharp", Image.fromarray(sharpened)))

    # 8. Crop center region only (denomination usually in center/corner)
    h, w = gray.shape
    crops = [
        ("crop_center", gray[h//4:3*h//4, w//4:3*w//4]),
        ("crop_topleft", gray[0:h//2, 0:w//2]),
        ("crop_topright", gray[0:h//2, w//2:]),
        ("crop_botleft", gray[h//2:, 0:w//2]),
        ("crop_botright", gray[h//2:, w//2:]),
    ]
    for name, crop in crops:
        if crop.size > 0:
            # Upscale crops for better OCR
            crop_up = cv2.resize(crop, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
            results.append((name, Image.fromarray(crop_up)))

    return results
