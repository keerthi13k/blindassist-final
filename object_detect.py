import numpy as np
import cv2
from PIL import Image
import os
import urllib.request

TAMIL_LABELS = {
    "person": "நபர்", "car": "கார்", "bicycle": "சைக்கிள்",
    "motorcycle": "மோட்டார் சைக்கிள்", "bus": "பஸ்", "truck": "லாரி",
    "chair": "நாற்காலி", "dining table": "மேசை", "couch": "சோபா",
    "sofa": "சோபா", "bed": "கட்டில்", "bottle": "பாட்டில்",
    "cup": "கோப்பை", "bowl": "கிண்ணம்", "laptop": "லேப்டாப்",
    "cell phone": "மொபைல் போன்", "tv": "தொலைக்காட்சி",
    "book": "புத்தகம்", "dog": "நாய்", "cat": "பூனை",
    "bird": "பறவை", "clock": "கடிகாரம்", "knife": "கத்தி",
    "fork": "முள்கரண்டி", "spoon": "தேக்கரண்டி",
    "refrigerator": "குளிர்சாதனப் பெட்டி", "umbrella": "குடை",
    "backpack": "பை", "bench": "இருக்கை",
    "traffic light": "போக்குவரத்து விளக்கு",
    "banana": "வாழைப்பழம்", "apple": "ஆப்பிள்",
    "orange": "ஆரஞ்சு", "pizza": "பிட்சா", "cake": "கேக்",
    "keyboard": "கீபோர்டு", "mouse": "மவுஸ்",
    "remote": "ரிமோட்", "sink": "சிங்க்", "toilet": "கழிவறை",
    "vase": "பூச்சட்டி", "scissors": "கத்தரிக்கோல்",
    "teddy bear": "பொம்மை", "toothbrush": "பல் தூரிகை",
    "horse": "குதிரை", "cow": "பசு", "elephant": "யானை",
    "sheep": "ஆடு", "zebra": "வரிக்குதிரை",
    "giraffe": "ஒட்டகச்சிவிங்கி", "sports ball": "பந்து",
    "skateboard": "ஸ்கேட்போர்டு", "pizza": "பிட்சா",
    "sandwich": "சாண்ட்விச்", "hot dog": "ஹாட் டாக்",
    "potted plant": "盆植物", "wine glass": "மது கோப்பை",
    "airplane": "விமானம்", "boat": "படகு", "train": "ரயில்",
}

# YOLOv8 COCO class names (80 classes)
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

MODEL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models")

def get_tamil(label):
    return TAMIL_LABELS.get(label.lower(), label)


def detect_objects(img_array, confidence_threshold=0.4):
    # Try YOLOv8 first (most accurate, 80 classes)
    try:
        return _detect_yolov8(img_array, confidence_threshold)
    except Exception as e:
        print(f"YOLOv8 failed: {e}")

    # Try OpenCV DNN with YOLO weights
    try:
        return _detect_yolo_opencv(img_array, confidence_threshold)
    except Exception as e:
        print(f"YOLO opencv failed: {e}")

    # Last resort: face + contour
    return _detect_fallback(img_array)


def _detect_yolov8(img_array, confidence_threshold):
    from ultralytics import YOLO
    import tempfile

    model_path = os.path.join(MODEL_DIR, "yolov8n.pt")
    os.makedirs(MODEL_DIR, exist_ok=True)

    # Downloads automatically on first run (~6MB)
    model = YOLO(model_path if os.path.exists(model_path) else "yolov8n.pt")

    # Save model to our dir for future use
    if not os.path.exists(model_path):
        import shutil
        default_path = os.path.expanduser("~/.cache/ultralytics/yolov8n.pt")
        if os.path.exists(default_path):
            shutil.copy(default_path, model_path)

    results = model(img_array, conf=confidence_threshold, verbose=False)
    result = results[0]

    objects = []
    annotated = img_array.copy()

    for box in result.boxes:
        cls_id = int(box.cls[0])
        conf = float(box.conf[0])
        label = YOLO_CLASSES[cls_id] if cls_id < len(YOLO_CLASSES) else f"object_{cls_id}"
        objects.append(label)

        # Draw box
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        cv2.rectangle(annotated, (x1, y1), (x2, y2), (124, 58, 237), 3)
        cv2.putText(annotated, f"{label} {conf:.0%}",
                    (x1, max(y1 - 10, 20)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (124, 58, 237), 2)

    objects = list(dict.fromkeys(objects))  # deduplicate

    if not objects:
        return _detect_fallback(img_array)

    return {
        "objects": objects,
        "english_description": build_english_description(objects),
        "tamil_description": build_tamil_description(objects),
        "annotated_image": annotated
    }


def _detect_yolo_opencv(img_array, confidence_threshold):
    """OpenCV DNN with YOLOv3-tiny as fallback"""
    weights_path = os.path.join(MODEL_DIR, "yolov3-tiny.weights")
    cfg_path = os.path.join(MODEL_DIR, "yolov3-tiny.cfg")
    os.makedirs(MODEL_DIR, exist_ok=True)

    if not os.path.exists(weights_path):
        print("Downloading YOLOv3-tiny weights (~35MB)...")
        urllib.request.urlretrieve(
            "https://pjreddie.com/media/files/yolov3-tiny.weights",
            weights_path
        )
    if not os.path.exists(cfg_path):
        urllib.request.urlretrieve(
            "https://raw.githubusercontent.com/pjreddie/darknet/master/cfg/yolov3-tiny.cfg",
            cfg_path
        )

    net = cv2.dnn.readNet(weights_path, cfg_path)
    layer_names = net.getLayerNames()
    output_layers = [layer_names[i - 1] for i in net.getUnconnectedOutLayers().flatten()]

    img_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
    h, w = img_bgr.shape[:2]
    blob = cv2.dnn.blobFromImage(img_bgr, 1/255.0, (416, 416), swapRB=True, crop=False)
    net.setInput(blob)
    outs = net.forward(output_layers)

    objects = []
    boxes, confidences, class_ids = [], [], []

    for out in outs:
        for detection in out:
            scores = detection[5:]
            class_id = np.argmax(scores)
            confidence = scores[class_id]
            if confidence > confidence_threshold:
                cx, cy = int(detection[0]*w), int(detection[1]*h)
                dw, dh = int(detection[2]*w), int(detection[3]*h)
                x, y = cx - dw//2, cy - dh//2
                boxes.append([x, y, dw, dh])
                confidences.append(float(confidence))
                class_ids.append(class_id)

    indices = cv2.dnn.NMSBoxes(boxes, confidences, confidence_threshold, 0.4)
    annotated = img_array.copy()

    if len(indices) > 0:
        for i in indices.flatten():
            label = YOLO_CLASSES[class_ids[i]] if class_ids[i] < len(YOLO_CLASSES) else "object"
            objects.append(label)
            x, y, dw, dh = boxes[i]
            cv2.rectangle(annotated, (x, y), (x+dw, y+dh), (124, 58, 237), 3)
            cv2.putText(annotated, f"{label} {confidences[i]:.0%}",
                        (x, max(y-10, 20)), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (124, 58, 237), 2)

    objects = list(dict.fromkeys(objects))
    if not objects:
        return _detect_fallback(img_array)

    return {
        "objects": objects,
        "english_description": build_english_description(objects),
        "tamil_description": build_tamil_description(objects),
        "annotated_image": annotated
    }


def _detect_fallback(img_array):
    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    h, w = gray.shape
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    faces = face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(40, 40))
    objects = []
    annotated = img_array.copy()
    if len(faces) > 0:
        for (x, y, fw, fh) in faces:
            objects.append("person")
            cv2.rectangle(annotated, (x, y), (x+fw, y+fh), (124, 58, 237), 3)
            cv2.putText(annotated, "person", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (124, 58, 237), 2)
    if not objects:
        objects = ["scene"]
    return {
        "objects": objects,
        "english_description": build_english_description(objects),
        "tamil_description": build_tamil_description(objects),
        "annotated_image": annotated if len(faces) > 0 else None
    }


def build_english_description(objects):
    if not objects or objects == ["scene"]:
        return "Could not identify specific objects. Try a clearer, well-lit image closer to the subject."
    if len(objects) == 1:
        return f"I can see a {objects[0]} in the image."
    listed = ", ".join(objects[:-1]) + f" and {objects[-1]}"
    return f"I can see {listed} in the scene."


def build_tamil_description(objects):
    if not objects or objects == ["scene"]:
        return "பொருட்களை அடையாளம் காண முடியவில்லை. தெளிவான படத்தை பயன்படுத்துங்கள்."
    tamil_objects = [get_tamil(o) for o in objects]
    if len(tamil_objects) == 1:
        return f"உங்கள் முன்னால் {tamil_objects[0]} இருக்கிறது."
    listed = ", ".join(tamil_objects[:-1]) + f" மற்றும் {tamil_objects[-1]}"
    return f"உங்கள் சுற்றில் {listed} இருக்கின்றன."
