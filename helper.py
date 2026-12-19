
import os
import re
import cv2
import numpy as np
import pandas as pd

from datetime import datetime
from pathlib import Path

from settings import (
    STUDENT_IMAGE_DIR,
    ALLOWED_IMAGE_EXTENSIONS,
    ATTENDANCE_CSV_PATH,
    DATE_FORMAT,
    TIME_FORMAT,
    FACE_IMAGE_WIDTH,
    FACE_IMAGE_HEIGHT
)


# ==========================================
# STUDENT VALIDATION
# ==========================================

def validate_student_details(
    roll_number,
    student_name,
    department,
    year
):
    """Validate student registration details."""

    if not roll_number.strip():
        return False, "Roll number is required."

    if not student_name.strip():
        return False, "Student name is required."

    if not department.strip():
        return False, "Department is required."

    if not year.strip():
        return False, "Year is required."

    if not re.fullmatch(r"[A-Za-z0-9_-]+", roll_number.strip()):
        return False, "Invalid roll number."

    if not re.fullmatch(r"[A-Za-z ]+", student_name.strip()):
        return False, "Student name should contain only letters."

    return True, "Student details are valid."


# ==========================================
# EMAIL VALIDATION
# ==========================================

def validate_email(email):

    if not email:
        return True

    pattern = r"^[\w.-]+@[\w.-]+\.[A-Za-z]{2,}$"

    if re.fullmatch(pattern, email.strip()):
        return True

    return False


# ==========================================
# PHONE NUMBER VALIDATION
# ==========================================

def validate_phone(phone):

    if not phone:
        return True

    phone = phone.strip()

    return bool(re.fullmatch(r"\+?[0-9]{10,15}", phone))


# ==========================================
# IMAGE VALIDATION
# ==========================================

def validate_image(image_path):
    """Check whether an image exists and has a valid extension."""

    image_path = Path(image_path)

    if not image_path.exists():
        return False

    if image_path.suffix.lower() not in ALLOWED_IMAGE_EXTENSIONS:
        return False

    return True


# ==========================================
# FACE DETECTION
# ==========================================

def detect_face(image):
    """Detect faces using OpenCV Haar Cascade."""

    if image is None:
        return []

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    cascade_path = (
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    face_cascade = cv2.CascadeClassifier(cascade_path)

    if face_cascade.empty():
        raise RuntimeError("Unable to load Haar Cascade classifier.")

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5,
        minSize=(50, 50)
    )

    return faces


# ==========================================
# FACE IMAGE PREPROCESSING
# ==========================================

def preprocess_face(image):
    """Convert detected face into grayscale and resize it."""

    if image is None:
        return None

    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image.copy()

    resized = cv2.resize(
        gray,
        (FACE_IMAGE_WIDTH, FACE_IMAGE_HEIGHT)
    )

    resized = cv2.equalizeHist(resized)

    return resized


# ==========================================
# SAVE STUDENT FACE IMAGE
# ==========================================

def save_student_image(roll_number, image):
    """Save a student's face image."""

    if image is None:
        return None

    if not re.fullmatch(r"[A-Za-z0-9_-]+", roll_number.strip()):
        raise ValueError("Invalid roll number.")

    image_name = f"{roll_number}.jpg"

    image_path = Path(STUDENT_IMAGE_DIR) / image_name

    Path(STUDENT_IMAGE_DIR).mkdir(
        parents=True,
        exist_ok=True
    )

    success = cv2.imwrite(
        str(image_path),
        image
    )

    if not success:
        return None

    return str(image_path)


# ==========================================
# LOAD IMAGE
# ==========================================

def load_image(image_path):

    if not validate_image(image_path):
        return None

    image = cv2.imread(str(image_path))

    return image


# ==========================================
# DATE AND TIME
# ==========================================

def get_current_date():

    return datetime.now().strftime(DATE_FORMAT)


def get_current_time():

    return datetime.now().strftime(TIME_FORMAT)


def get_current_datetime():

    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ==========================================
# ATTENDANCE PERCENTAGE
# ==========================================

def calculate_attendance_percentage(
    total_classes,
    present_classes
):
    """Calculate attendance percentage."""

    if total_classes <= 0:
        return 0.0

    percentage = (
        present_classes / total_classes
    ) * 100

    return round(percentage, 2)


# ==========================================
# ATTENDANCE STATUS
# ==========================================

def get_attendance_status(percentage):

    if percentage >= 75:
        return "Good"

    elif percentage >= 60:
        return "Warning"

    else:
        return "Low"


# ==========================================
# CONVERT DATABASE ROWS TO DATAFRAME
# ==========================================

def records_to_dataframe(records):

    if not records:
        return pd.DataFrame()

    return pd.DataFrame(
        [dict(record) for record in records]
    )


# ==========================================
# EXPORT ATTENDANCE TO CSV
# ==========================================

def export_attendance_csv(records):
    """Export attendance records to a CSV file."""

    if not records:
        return False

    dataframe = records_to_dataframe(records)

    output_path = Path(ATTENDANCE_CSV_PATH)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    dataframe.to_csv(
        output_path,
        index=False,
        encoding="utf-8"
    )

    return True


# ==========================================
# FORMAT DATE
# ==========================================

def format_date(date_value):

    try:

        date_object = datetime.strptime(
            str(date_value),
            "%Y-%m-%d"
        )

        return date_object.strftime("%d-%m-%Y")

    except (ValueError, TypeError):

        return str(date_value)


# ==========================================
# FORMAT TIME
# ==========================================

def format_time(time_value):

    try:

        time_object = datetime.strptime(
            str(time_value),
            "%H:%M:%S"
        )

        return time_object.strftime("%I:%M:%S %p")

    except (ValueError, TypeError):

        return str(time_value)


# ==========================================
# GET IMAGE INFORMATION
# ==========================================

def get_image_information(image_path):

    image = load_image(image_path)

    if image is None:
        return None

    height, width = image.shape[:2]

    return {
        "width": width,
        "height": height,
        "channels": image.shape[2] if len(image.shape) == 3 else 1
    }


# ==========================================
# DELETE STUDENT IMAGE
# ==========================================

def delete_student_image(roll_number):

    image_path = Path(STUDENT_IMAGE_DIR) / f"{roll_number}.jpg"

    if image_path.exists():

        image_path.unlink()

        return True

    return False
