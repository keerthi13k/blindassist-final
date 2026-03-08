import cv2
import numpy as np
from PIL import Image
import os
import urllib.request

YOLO_CLASSES = [
    "person","bicycle","car","motorcycle","airplane","bus","train","truck",
    "boat","traffic light","fire hydrant","stop sign","parking meter","bench",
    "bird","cat","dog","horse","sheep","cow","elephant","bear","zebra","giraffe",
    "backpack","umbrella","handbag","tie","suitcase","frisbee","skis","snowboard",
    "sports ball","kite","baseball bat","baseball glove","skateboard","surfboard",
    "tennis racket","bottle","wine glass","cup","fork","knife","spoon","bowl",
    "banana","apple","sandwich","orange","broccoli","carrot","hot dog","pizza",
    "donut","cake","chair","couch","potted plant","bed","dining table","toilet",
    "tv","laptop","mouse","remote","keyboard","cell phone","microwave","oven",
    "toaster","sink","refrigerator","book","clock","vase","scissors","teddy bear",
    "hair drier","toothbrush"
]

TAMIL_OBJECTS = {
    "person": "நபர்", "chair": "நாற்காலி", "dining table": "மேசை",
    "car": "கார்", "motorcycle": "மோட்டார் சைக்கிள்", "bicycle": "சைக்கிள்",
    "dog": "நாய்", "cat": "பூனை", "couch": "சோபா", "bed": "கட்டில்",
    "bottle": "பாட்டில்", "cup": "கோப்பை", "bowl": "கிண்ணம்",
    "laptop": "லேப்டாப்", "tv": "தொலைக்காட்சி", "refrigerator": "குளிர்சாதனப் பெட்டி",
    "bench": "இருக்கை", "bus": "பஸ்", "truck": "லாரி", "toilet": "கழிவறை",
    "sink": "சிங்க்", "clock": "கடிகாரம்", "vase": "பூச்சட்டி",
    "potted plant": "செடி", "backpack": "பை", "umbrella": "குடை",
    "cell phone": "மொபைல்", "book": "புத்தகம்", "scissors": "கத்தரிக்கோல்",
    "knife": "கத்தி", "sports ball": "பந்து", "teddy bear": "பொம்மை",
}

def get_tamil(label):
    return TAMIL_OBJECTS.get(label.lower(), label)

def estimate_obstacle(img_array):
    """Detect ALL objects, estimate proximity by bounding box size, map everything."""
    try:
        return _yolo_obstacle_map(img_array)
    except Exception as e:
        print(f"YOLO obstacle failed: {e}")
        return _opencv_obstacle_map(img_array)


def _yolo_obstacle_map(img_array):
    from ultralytics import YOLO

    MODEL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models")
    model_path = os.path.join(MODEL_DIR, "yolov8n.pt")
    model = YOLO(model_path if os.path.exists(model_path) else "yolov8n.pt")

    results = model(img_array, conf=0.3, verbose=False)
    result = results[0]

    h, w = img_array.shape[:2]
    frame_area = h * w

    detected_objects = []
    annotated = img_array.copy()

    for box in result.boxes:
        cls_id = int(box.cls[0])
        conf = float(box.conf[0])
        label = YOLO_CLASSES[cls_id] if cls_id < len(YOLO_CLASSES) else "object"

        x1, y1, x2, y2 = map(int, box.xyxy[0])
        obj_area = (x2 - x1) * (y2 - y1)
        area_ratio = obj_area / frame_area

        # Proximity based on bounding box area relative to frame
        if area_ratio > 0.35:
            proximity = "VERY CLOSE"
            danger = "HIGH"
            color = (220, 50, 50)      # Red
            tamil_prox = "மிகவும் அருகில்"
        elif area_ratio > 0.15:
            proximity = "CLOSE"
            danger = "MEDIUM"
            color = (220, 150, 50)     # Orange
            tamil_prox = "அருகில்"
        elif area_ratio > 0.05:
            proximity = "NEARBY"
            danger = "LOW"
            color = (50, 180, 220)     # Blue
            tamil_prox = "சற்று தூரத்தில்"
        else:
            proximity = "FAR"
            danger = "SAFE"
            color = (50, 200, 100)     # Green
            tamil_prox = "தூரத்தில்"

        # Position in frame (left/center/right)
        cx = (x1 + x2) // 2
        if cx < w // 3:
            position = "left"
            tamil_pos = "இடதுபுறம்"
        elif cx > 2 * w // 3:
            position = "right"
            tamil_pos = "வலதுபுறம்"
        else:
            position = "center"
            tamil_pos = "நேரடியாக முன்னால்"

        detected_objects.append({
            "label": label,
            "tamil": get_tamil(label),
            "proximity": proximity,
            "danger": danger,
            "position": position,
            "tamil_pos": tamil_pos,
            "tamil_prox": tamil_prox,
            "area_ratio": area_ratio,
            "confidence": conf,
            "color": color,
        })

        # Draw annotated box
        cv2.rectangle(annotated, (x1, y1), (x2, y2), color, 3)
        label_text = f"{label} | {proximity}"
        cv2.putText(annotated, label_text, (x1, max(y1 - 12, 20)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.65, color, 2)

        # Add proximity bar on bottom of box
        bar_h = 8
        bar_fill = int((x2 - x1) * min(area_ratio * 3, 1.0))
        cv2.rectangle(annotated, (x1, y2), (x1 + bar_fill, y2 + bar_h), color, -1)

    if not detected_objects:
        return {
            "danger": False,
            "level": "SAFE",
            "objects": [],
            "english": "✅ No obstacles detected. Path appears clear.",
            "tamil": "✅ தடைகள் எதுவும் இல்லை. வழி தெளிவாக உள்ளது.",
            "annotated_image": annotated,
            "summary": []
        }

    # Sort by danger level
    danger_order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2, "SAFE": 3}
    detected_objects.sort(key=lambda x: (danger_order[x["danger"]], -x["area_ratio"]))

    # Build english summary
    high = [o for o in detected_objects if o["danger"] == "HIGH"]
    medium = [o for o in detected_objects if o["danger"] == "MEDIUM"]
    low = [o for o in detected_objects if o["danger"] in ["LOW", "SAFE"]]

    english_parts = []
    tamil_parts = []

    if high:
        names = ", ".join([f"{o['label']} ({o['position']})" for o in high])
        english_parts.append(f"🚨 DANGER — {names} very close!")
        tamil_names = ", ".join([f"{o['tamil']} {o['tamil_pos']}" for o in high])
        tamil_parts.append(f"🚨 அபாயம் — {tamil_names} மிகவும் அருகில் உள்ளது!")

    if medium:
        names = ", ".join([f"{o['label']} ({o['position']})" for o in medium])
        english_parts.append(f"⚠️ CAUTION — {names} nearby.")
        tamil_names = ", ".join([f"{o['tamil']} {o['tamil_pos']}" for o in medium])
        tamil_parts.append(f"⚠️ கவனம் — {tamil_names} அருகில் உள்ளது.")

    if low:
        names = ", ".join([o['label'] for o in low])
        english_parts.append(f"ℹ️ Also visible: {names}.")

    overall_danger = len(high) > 0 or len(medium) > 0

    return {
        "danger": overall_danger,
        "level": "HIGH" if high else ("MEDIUM" if medium else "SAFE"),
        "objects": detected_objects,
        "english": "\n".join(english_parts) if english_parts else "✅ All clear.",
        "tamil": " ".join(tamil_parts) if tamil_parts else "✅ வழி தெளிவாக உள்ளது.",
        "annotated_image": annotated,
        "summary": detected_objects
    }


def _opencv_obstacle_map(img_array):
    """Fallback: contour + face detection based obstacle mapping"""
    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    h, w = gray.shape
    annotated = img_array.copy()
    detected_objects = []

    # Face detection
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    faces = face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(40, 40))
    for (x, y, fw, fh) in faces:
        area_ratio = (fw * fh) / (w * h)
        proximity = "VERY CLOSE" if area_ratio > 0.2 else "CLOSE" if area_ratio > 0.08 else "NEARBY"
        danger = "HIGH" if proximity == "VERY CLOSE" else "MEDIUM"
        color = (220, 50, 50) if danger == "HIGH" else (220, 150, 50)
        cv2.rectangle(annotated, (x, y), (x+fw, y+fh), color, 3)
        cv2.putText(annotated, f"person | {proximity}", (x, max(y-10, 20)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.65, color, 2)
        cx = x + fw // 2
        position = "left" if cx < w//3 else "right" if cx > 2*w//3 else "center"
        detected_objects.append({
            "label": "person", "tamil": "நபர்",
            "proximity": proximity, "danger": danger,
            "position": position, "color": color
        })

    # Contour detection for other obstacles
    blurred = cv2.GaussianBlur(gray, (7, 7), 0)
    edges = cv2.Canny(blurred, 30, 100)
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for cnt in contours:
        area = cv2.contourArea(cnt)
        area_ratio = area / (w * h)
        if area_ratio < 0.04:
            continue
        x, y, cw, ch = cv2.boundingRect(cnt)
        proximity = "VERY CLOSE" if area_ratio > 0.3 else "CLOSE" if area_ratio > 0.12 else "NEARBY"
        danger = "HIGH" if proximity == "VERY CLOSE" else "MEDIUM" if proximity == "CLOSE" else "LOW"
        color = (220, 50, 50) if danger == "HIGH" else (220, 150, 50) if danger == "MEDIUM" else (50, 180, 220)
        cv2.rectangle(annotated, (x, y), (x+cw, y+ch), color, 2)
        cx = x + cw // 2
        position = "left" if cx < w//3 else "right" if cx > 2*w//3 else "center"
        detected_objects.append({
            "label": "obstacle", "tamil": "தடை",
            "proximity": proximity, "danger": danger,
            "position": position, "color": color
        })

    if not detected_objects:
        return {
            "danger": False, "level": "SAFE", "objects": [],
            "english": "✅ No obstacles detected. Path appears clear.",
            "tamil": "✅ தடைகள் எதுவும் இல்லை. வழி தெளிவாக உள்ளது.",
            "annotated_image": annotated, "summary": []
        }

    high = [o for o in detected_objects if o["danger"] == "HIGH"]
    medium = [o for o in detected_objects if o["danger"] == "MEDIUM"]
    english = ""
    tamil = ""
    if high:
        english += f"🚨 DANGER — obstacle very close on {high[0]['position']}! Stop immediately."
        tamil += f"🚨 அபாயம் — {high[0]['tamil']} மிகவும் அருகில் உள்ளது! உடனே நிறுத்துங்கள்."
    if medium:
        english += f"\n⚠️ CAUTION — obstacle nearby on {medium[0]['position']}."
        tamil += f" ⚠️ கவனம் — {medium[0]['tamil']} அருகில் உள்ளது."

    return {
        "danger": bool(high or medium),
        "level": "HIGH" if high else "MEDIUM" if medium else "LOW",
        "objects": detected_objects,
        "english": english or "⚠️ Objects detected nearby. Proceed carefully.",
        "tamil": tamil or "⚠️ பொருட்கள் அருகில் உள்ளன. கவனமாக நடங்கள்.",
        "annotated_image": annotated,
        "summary": detected_objects
    }
