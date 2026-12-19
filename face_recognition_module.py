
import cv2
import json
import numpy as np

from pathlib import Path

from settings import (
    STUDENT_IMAGE_DIR,
    FACE_MODEL_PATH,
    FACE_DATA_DIR,
    FACE_IMAGE_WIDTH,
    FACE_IMAGE_HEIGHT,
    FACE_CONFIDENCE_THRESHOLD
)

from database import get_all_students, get_student_by_roll


# ==========================================
# CREATE LABEL MAP PATH
# ==========================================

LABEL_MAP_PATH = FACE_DATA_DIR / "label_map.json"


# ==========================================
# CHECK LBPH AVAILABILITY
# ==========================================

def get_face_recognizer():
    """Create an OpenCV LBPH face recognizer."""

    if not hasattr(cv2, "face"):
        raise RuntimeError(
            "LBPH is unavailable. Install opencv-contrib-python "
            "using: python -m pip install opencv-contrib-python"
        )

    return cv2.face.LBPHFaceRecognizer_create()


# ==========================================
# PREPROCESS FACE IMAGE
# ==========================================

def preprocess_face_image(image):
    """Convert an image into a standard grayscale face image."""

    if image is None:
        return None

    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image.copy()

    gray = cv2.resize(
        gray,
        (FACE_IMAGE_WIDTH, FACE_IMAGE_HEIGHT)
    )

    gray = cv2.equalizeHist(gray)

    return gray


# ==========================================
# TRAIN FACE RECOGNITION MODEL
# ==========================================

def train_face_recognizer():
    """Train LBPH model using registered student face images."""

    students = get_all_students()

    face_images = []
    labels = []

    label_map = {}
    current_label = 0

    for student in students:

        roll_number = student["roll_number"]

        image_path = student["face_image"]

        if not image_path:
            image_path = STUDENT_IMAGE_DIR / f"{roll_number}.jpg"
        else:
            image_path = Path(image_path)

        if not image_path.exists():
            print(f"Face image not found: {roll_number}")
            continue

        image = cv2.imread(str(image_path))

        if image is None:
            print(f"Unable to read image: {roll_number}")
            continue

        processed_face = preprocess_face_image(image)

        if processed_face is None:
            continue

        face_images.append(processed_face)
        labels.append(current_label)

        label_map[str(current_label)] = roll_number

        current_label += 1

    if len(face_images) == 0:
        return False, "No student face images found. Register students first."

    if len(face_images) < 2:
        return False, "Register at least two students before training."

    try:
        recognizer = get_face_recognizer()

        recognizer.train(
            face_images,
            np.array(labels, dtype=np.int32)
        )

        FACE_DATA_DIR.mkdir(parents=True, exist_ok=True)

        recognizer.write(str(FACE_MODEL_PATH))

        with open(LABEL_MAP_PATH, "w", encoding="utf-8") as file:
            json.dump(label_map, file, indent=4)

        return True, (
            f"Model trained successfully using "
            f"{len(face_images)} student images."
        )

    except Exception as error:
        return False, f"Training failed: {error}"


# ==========================================
# LOAD TRAINED MODEL
# ==========================================

def load_trained_model():
    """Load the saved LBPH model and student label mapping."""

    if not FACE_MODEL_PATH.exists():
        raise FileNotFoundError(
            "Trained model not found. Please train the model first."
        )

    if not LABEL_MAP_PATH.exists():
        raise FileNotFoundError(
            "Student label mapping not found. Train the model again."
        )

    recognizer = get_face_recognizer()

    recognizer.read(str(FACE_MODEL_PATH))

    with open(LABEL_MAP_PATH, "r", encoding="utf-8") as file:
        label_map = json.load(file)

    return recognizer, label_map


# ==========================================
# RECOGNIZE STUDENT FACE
# ==========================================

def recognize_face(face_image):
    """
    Recognize a student face.

    Returns:
        roll_number, confidence
        or None, confidence if not recognized.
    """

    try:
        recognizer, label_map = load_trained_model()

        processed_face = preprocess_face_image(face_image)

        if processed_face is None:
            return None, None

        label, confidence = recognizer.predict(processed_face)

        roll_number = label_map.get(str(label))

        if roll_number is None:
            return None, float(confidence)

        if confidence <= FACE_CONFIDENCE_THRESHOLD:
            return roll_number, float(confidence)

        return None, float(confidence)

    except Exception as error:
        print(f"Face recognition error: {error}")
        return None, None


# ==========================================
# GET RECOGNIZED STUDENT DETAILS
# ==========================================

def get_recognized_student(face_image):
    """Recognize a face and return the student's database record."""

    roll_number, confidence = recognize_face(face_image)

    if roll_number is None:
        return None, confidence

    student = get_student_by_roll(roll_number)

    return student, confidence


# ==========================================
# CHECK MODEL STATUS
# ==========================================

def is_model_trained():
    """Check whether model and label mapping exist."""

    return (
        FACE_MODEL_PATH.exists()
        and LABEL_MAP_PATH.exists()
    )
