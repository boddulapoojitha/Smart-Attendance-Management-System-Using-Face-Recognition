
from pathlib import Path
import os
from dotenv import load_dotenv


# ==========================================
# PROJECT BASE DIRECTORY
# ==========================================

BASE_DIR = Path(__file__).resolve().parent


# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv(BASE_DIR / ".env")


# ==========================================
# APPLICATION SETTINGS
# ==========================================

APP_TITLE = "Smart Attendance Management System"

APP_VERSION = "1.0.0"

APP_DESCRIPTION = (
    "Face Recognition Based Student Attendance System"
)


# ==========================================
# LOGIN SETTINGS
# ==========================================

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")

ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "Admin@123")

FACULTY_USERNAME = os.getenv("FACULTY_USERNAME", "faculty")

FACULTY_PASSWORD = os.getenv("FACULTY_PASSWORD", "Faculty@123")


# ==========================================
# DATABASE SETTINGS
# ==========================================

DATABASE_DIR = BASE_DIR / "database"

DATABASE_PATH = DATABASE_DIR / "attendance.db"


# ==========================================
# STUDENT IMAGE SETTINGS
# ==========================================

STUDENTS_DIR = BASE_DIR / "students"

STUDENT_IMAGE_DIR = STUDENTS_DIR / "student_face_images"

ALLOWED_IMAGE_EXTENSIONS = [
    ".jpg",
    ".jpeg",
    ".png"
]


# ==========================================
# FACE RECOGNITION SETTINGS
# ==========================================

FACE_DATA_DIR = BASE_DIR / "face_data"

FACE_MODEL_PATH = FACE_DATA_DIR / "face_encodings.yml"

FACE_CONFIDENCE_THRESHOLD = 70

FACE_IMAGE_WIDTH = 200

FACE_IMAGE_HEIGHT = 200


# ==========================================
# ATTENDANCE SETTINGS
# ==========================================

ATTENDANCE_DIR = BASE_DIR / "attendance_records"

DAILY_REPORT_DIR = ATTENDANCE_DIR / "daily_reports"

MONTHLY_REPORT_DIR = ATTENDANCE_DIR / "monthly_reports"

ATTENDANCE_CSV_PATH = ATTENDANCE_DIR / "attendance.csv"

PREVENT_DUPLICATE_ATTENDANCE = True


# ==========================================
# ASSETS SETTINGS
# ==========================================

ASSETS_DIR = BASE_DIR / "assets"

LOGO_PATH = ASSETS_DIR / "logo.png"

CSS_PATH = ASSETS_DIR / "style.css"


# ==========================================
# CREATE REQUIRED DIRECTORIES
# ==========================================

REQUIRED_DIRECTORIES = [
    DATABASE_DIR,
    STUDENTS_DIR,
    STUDENT_IMAGE_DIR,
    FACE_DATA_DIR,
    ATTENDANCE_DIR,
    DAILY_REPORT_DIR,
    MONTHLY_REPORT_DIR,
    ASSETS_DIR
]


def create_directories():

    for directory in REQUIRED_DIRECTORIES:
        directory.mkdir(parents=True, exist_ok=True)


# ==========================================
# INITIALIZE PROJECT DIRECTORIES
# ==========================================

create_directories()


# ==========================================
# DATE AND TIME SETTINGS
# ==========================================

DATE_FORMAT = "%Y-%m-%d"

TIME_FORMAT = "%H:%M:%S"

DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"


# ==========================================
# SYSTEM SETTINGS
# ==========================================

TIMEZONE = "Asia/Kolkata"

DEBUG = os.getenv("DEBUG", "False").lower() == "true"
