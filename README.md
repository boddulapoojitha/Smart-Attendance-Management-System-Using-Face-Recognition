
# Smart Attendance Management System Using Face Recognition

## 1. Project Overview

The Smart Attendance Management System is a Python-based application that uses face recognition technology to automatically identify students and record their attendance.

The system helps colleges reduce manual attendance work, save time, and maintain digital attendance records.

## 2. Project Objectives

- Automate student attendance using face recognition.
- Reduce manual attendance work.
- Maintain student information securely.
- Prevent duplicate attendance entries.
- Generate daily and monthly attendance reports.
- Provide an admin and faculty dashboard.

## 3. Features

- Admin Login
- Faculty Login
- Student Registration
- Face Detection
- Face Recognition
- Automatic Attendance Marking
- Duplicate Attendance Prevention
- Subject Management
- Class Management
- Attendance Reports
- Dashboard and Statistics
- CSV Report Export

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | User interface |
| OpenCV | Face detection and recognition |
| NumPy | Image processing |
| Pandas | Attendance reports |
| SQLite | Database |
| Pillow | Image processing |
| Python-dotenv | Environment configuration |

## 5. Project Structure

```text
smart_attendance/
│
├── app.py
├── settings.py
├── database.py
├── helper.py
│
├── admin_login.py
├── faculty_login.py
│
├── student_registration.py
├── face_detection.py
├── face_recognition_module.py
│
├── attendance.py
├── attendance_report.py
│
├── subject_management.py
├── class_management.py
├── dashboard.py
│
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── database/
│   └── attendance.db
│
├── students/
│   └── student_face_images/
│
├── face_data/
│   ├── face_encodings.yml
│   └── label_map.json
│
├── attendance_records/
│   ├── daily_reports/
│   ├── monthly_reports/
│   └── attendance.csv
│
└── assets/
    ├── logo.png
    └── style.css
```

## 6. Installation and Setup

### Step 1: Install Python

Install Python 3.10 or later.

Download:
https://www.python.org/downloads/

### Step 2: Open the Project

Open the project folder in Visual Studio Code.

### Step 3: Create Virtual Environment

Open the VS Code terminal and run:

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Step 6: Initialize Database

```bash
python database.py
```

### Step 7: Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 7. Admin Login

Default development credentials:

- Username: Poojitha
- Password: Poojitha@123

## 8. Faculty Login

Default development credentials:

- Username: faculty
- Password: Faculty@123

Change these credentials in your `.env` file before sharing the application.

## 9. How to Use the Project

1. Open the application.
2. Login as Admin or Faculty.
3. Register student details.
4. Capture the student's face image.
5. Add subjects and classes.
6. Train the face recognition model.
7. Open Face Recognition Attendance.
8. Capture a student's face using the camera.
9. Recognize the student and mark attendance.
10. View daily, monthly, and student-wise reports.
11. Download attendance reports as CSV files.

## 10. Face Recognition Process

The system uses OpenCV's LBPH face recognizer.

Process:

1. Capture the student's face.
2. Detect the face using OpenCV.
3. Convert the face image into grayscale.
4. Resize and preprocess the image.
5. Train the recognition model using registered student images.
6. Compare the captured face with the trained model.
7. Identify the matching student.
8. Save attendance in the SQLite database.

## 11. Database

The application uses SQLite.

Database tables:

- Students
- Faculty
- Subjects
- Classes
- Attendance
- Attendance Sessions

## 12. Advantages

- Saves time.
- Reduces manual work.
- Provides digital attendance records.
- Generates reports quickly.
- Easy to use.
- No paid API required.

## 13. Limitations and Safety

- Face recognition accuracy depends on lighting and image quality.
- LBPH is suitable for a learning prototype, not a secure identity verification system.
- Printed photos may fool basic face recognition.
- Incorrect identification is possible.

Before real college deployment, obtain appropriate consent, conduct privacy and security reviews, test accuracy, add presentation-attack detection, and provide a manual attendance alternative.

## 14. Future Enhancements

- Mobile application integration.
- Cloud database integration.
- Advanced face recognition.
- Liveness detection.
- SMS and email notifications.
- Student attendance analytics.
- Parent notification system.

## 15. Author

Smart Attendance Management System Using Face Recognition

Developed as an academic project using Python, Streamlit, OpenCV, and SQLite.

---

**Note:** This project is developed for educational and demonstration purposes.
