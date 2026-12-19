
import sqlite3
from datetime import datetime

from settings import DATABASE_PATH


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():
    """Create and return a database connection."""

    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(
        str(DATABASE_PATH),
        check_same_thread=False
    )

    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


# ==========================================
# INITIALIZE DATABASE
# ==========================================

def initialize_database():
    """Create all required database tables."""

    connection = get_connection()
    cursor = connection.cursor()

    try:

        # STUDENTS TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                roll_number TEXT UNIQUE NOT NULL,
                student_name TEXT NOT NULL,
                department TEXT,
                year TEXT,
                section TEXT,
                email TEXT,
                phone TEXT,
                face_image TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # FACULTY TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS faculty (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                faculty_id TEXT UNIQUE NOT NULL,
                faculty_name TEXT NOT NULL,
                department TEXT,
                email TEXT UNIQUE,
                password TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # SUBJECTS TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS subjects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject_code TEXT UNIQUE NOT NULL,
                subject_name TEXT NOT NULL,
                department TEXT,
                semester TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # CLASSES TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS classes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                class_name TEXT NOT NULL,
                department TEXT,
                year TEXT,
                section TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # ATTENDANCE TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                subject_id INTEGER,
                class_id INTEGER,
                attendance_date TEXT NOT NULL,
                attendance_time TEXT NOT NULL,
                status TEXT DEFAULT 'Present',
                marked_by TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY(student_id)
                    REFERENCES students(id)
                    ON DELETE CASCADE,

                FOREIGN KEY(subject_id)
                    REFERENCES subjects(id)
                    ON DELETE SET NULL,

                FOREIGN KEY(class_id)
                    REFERENCES classes(id)
                    ON DELETE SET NULL,

                UNIQUE(student_id, subject_id, attendance_date)
            )
        """)

        # ATTENDANCE SESSIONS TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS attendance_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject_id INTEGER,
                class_id INTEGER,
                faculty_id INTEGER,
                session_date TEXT NOT NULL,
                start_time TEXT NOT NULL,
                end_time TEXT,
                status TEXT DEFAULT 'Active',
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY(subject_id)
                    REFERENCES subjects(id)
                    ON DELETE SET NULL,

                FOREIGN KEY(class_id)
                    REFERENCES classes(id)
                    ON DELETE SET NULL
            )
        """)

        # INDEXES
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_attendance_date
            ON attendance(attendance_date)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_attendance_student
            ON attendance(student_id)
        """)

        connection.commit()

        print("Database initialized successfully!")

    except Exception as error:
        connection.rollback()
        print("Database initialization error:", error)
        raise

    finally:
        connection.close()


# ==========================================
# STUDENT DATABASE FUNCTIONS
# ==========================================

def add_student(
    roll_number,
    student_name,
    department,
    year,
    section,
    email,
    phone,
    face_image
):
    connection = get_connection()

    try:
        connection.execute("""
            INSERT INTO students (
                roll_number,
                student_name,
                department,
                year,
                section,
                email,
                phone,
                face_image
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            roll_number,
            student_name,
            department,
            year,
            section,
            email,
            phone,
            str(face_image) if face_image else None
        ))

        connection.commit()

        return True, "Student registered successfully."

    except sqlite3.IntegrityError:
        return False, "Roll number already exists."

    except sqlite3.Error as error:
        return False, str(error)

    finally:
        connection.close()


def get_all_students():

    connection = get_connection()

    try:
        cursor = connection.execute("""
            SELECT * FROM students
            ORDER BY student_name
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def get_student_by_roll(roll_number):

    connection = get_connection()

    try:
        cursor = connection.execute("""
            SELECT * FROM students
            WHERE roll_number = ?
        """, (roll_number,))

        return cursor.fetchone()

    finally:
        connection.close()


def get_student_by_id(student_id):

    connection = get_connection()

    try:
        cursor = connection.execute("""
            SELECT * FROM students
            WHERE id = ?
        """, (student_id,))

        return cursor.fetchone()

    finally:
        connection.close()


def delete_student(roll_number):

    connection = get_connection()

    try:
        cursor = connection.execute("""
            DELETE FROM students
            WHERE roll_number = ?
        """, (roll_number,))

        connection.commit()

        if cursor.rowcount > 0:
            return True, "Student deleted successfully."

        return False, "Student not found."

    finally:
        connection.close()


# ==========================================
# FACULTY DATABASE FUNCTIONS
# ==========================================

def add_faculty(
    faculty_id,
    faculty_name,
    department,
    email,
    password
):

    connection = get_connection()

    try:
        connection.execute("""
            INSERT INTO faculty (
                faculty_id,
                faculty_name,
                department,
                email,
                password
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            faculty_id,
            faculty_name,
            department,
            email,
            password
        ))

        connection.commit()

        return True, "Faculty added successfully."

    except sqlite3.IntegrityError:
        return False, "Faculty ID or email already exists."

    except sqlite3.Error as error:
        return False, str(error)

    finally:
        connection.close()


def get_faculty(email, password):

    connection = get_connection()

    try:
        cursor = connection.execute("""
            SELECT * FROM faculty
            WHERE email = ? AND password = ?
        """, (email, password))

        return cursor.fetchone()

    finally:
        connection.close()


def get_all_faculty():

    connection = get_connection()

    try:
        cursor = connection.execute("""
            SELECT id, faculty_id, faculty_name, department, email
            FROM faculty
            ORDER BY faculty_name
        """)

        return cursor.fetchall()

    finally:
        connection.close()


# ==========================================
# SUBJECT DATABASE FUNCTIONS
# ==========================================

def add_subject(
    subject_code,
    subject_name,
    department,
    semester
):

    connection = get_connection()

    try:
        connection.execute("""
            INSERT INTO subjects (
                subject_code,
                subject_name,
                department,
                semester
            )
            VALUES (?, ?, ?, ?)
        """, (
            subject_code,
            subject_name,
            department,
            semester
        ))

        connection.commit()

        return True, "Subject added successfully."

    except sqlite3.IntegrityError:
        return False, "Subject code already exists."

    except sqlite3.Error as error:
        return False, str(error)

    finally:
        connection.close()


def get_all_subjects():

    connection = get_connection()

    try:
        cursor = connection.execute("""
            SELECT * FROM subjects
            ORDER BY subject_name
        """)

        return cursor.fetchall()

    finally:
        connection.close()


# ==========================================
# CLASS DATABASE FUNCTIONS
# ==========================================

def add_class(
    class_name,
    department,
    year,
    section
):

    connection = get_connection()

    try:
        connection.execute("""
            INSERT INTO classes (
                class_name,
                department,
                year,
                section
            )
            VALUES (?, ?, ?, ?)
        """, (
            class_name,
            department,
            year,
            section
        ))

        connection.commit()

        return True, "Class added successfully."

    except sqlite3.IntegrityError as error:
        return False, str(error)

    except sqlite3.Error as error:
        return False, str(error)

    finally:
        connection.close()


def get_all_classes():

    connection = get_connection()

    try:
        cursor = connection.execute("""
            SELECT * FROM classes
            ORDER BY class_name
        """)

        return cursor.fetchall()

    finally:
        connection.close()


# ==========================================
# ATTENDANCE DATABASE FUNCTIONS
# ==========================================

def mark_student_attendance(
    student_id,
    subject_id=None,
    class_id=None,
    marked_by="Faculty"
):

    connection = get_connection()

    current_date = datetime.now().strftime("%Y-%m-%d")
    current_time = datetime.now().strftime("%H:%M:%S")

    try:

        # Check for an existing attendance record.
        if subject_id is None:
            existing = connection.execute("""
                SELECT id FROM attendance
                WHERE student_id = ?
                AND attendance_date = ?
                AND subject_id IS NULL
            """, (student_id, current_date)).fetchone()

        else:
            existing = connection.execute("""
                SELECT id FROM attendance
                WHERE student_id = ?
                AND subject_id = ?
                AND attendance_date = ?
            """, (student_id, subject_id, current_date)).fetchone()

        if existing:
            return False, "Attendance already marked today."

        connection.execute("""
            INSERT INTO attendance (
                student_id,
                subject_id,
                class_id,
                attendance_date,
                attendance_time,
                status,
                marked_by
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            student_id,
            subject_id,
            class_id,
            current_date,
            current_time,
            "Present",
            marked_by
        ))

        connection.commit()

        return True, "Attendance marked successfully."

    except sqlite3.IntegrityError:
        return False, "Attendance already marked for this student and subject today."

    except sqlite3.Error as error:
        return False, str(error)

    finally:
        connection.close()


def get_attendance_by_date(attendance_date):

    connection = get_connection()

    try:
        cursor = connection.execute("""
            SELECT
                students.roll_number,
                students.student_name,
                subjects.subject_name,
                attendance.attendance_date,
                attendance.attendance_time,
                attendance.status,
                attendance.marked_by

            FROM attendance

            JOIN students
                ON attendance.student_id = students.id

            LEFT JOIN subjects
                ON attendance.subject_id = subjects.id

            WHERE attendance.attendance_date = ?

            ORDER BY attendance.attendance_time
        """, (attendance_date,))

        return cursor.fetchall()

    finally:
        connection.close()


def get_all_attendance():

    connection = get_connection()

    try:
        cursor = connection.execute("""
            SELECT
                students.roll_number,
                students.student_name,
                subjects.subject_name,
                attendance.attendance_date,
                attendance.attendance_time,
                attendance.status,
                attendance.marked_by

            FROM attendance

            JOIN students
                ON attendance.student_id = students.id

            LEFT JOIN subjects
                ON attendance.subject_id = subjects.id

            ORDER BY attendance.attendance_date DESC,
                     attendance.attendance_time DESC
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def get_student_attendance(student_id):

    connection = get_connection()

    try:
        cursor = connection.execute("""
            SELECT *
            FROM attendance
            WHERE student_id = ?
            ORDER BY attendance_date DESC
        """, (student_id,))

        return cursor.fetchall()

    finally:
        connection.close()


# ==========================================
# ATTENDANCE SESSION FUNCTIONS
# ==========================================

def create_attendance_session(
    subject_id,
    class_id,
    faculty_id
):

    connection = get_connection()

    try:
        session_date = datetime.now().strftime("%Y-%m-%d")
        start_time = datetime.now().strftime("%H:%M:%S")

        cursor = connection.execute("""
            INSERT INTO attendance_sessions (
                subject_id,
                class_id,
                faculty_id,
                session_date,
                start_time,
                status
            )
            VALUES (?, ?, ?, ?, ?, 'Active')
        """, (
            subject_id,
            class_id,
            faculty_id,
            session_date,
            start_time
        ))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


# ==========================================
# DASHBOARD STATISTICS
# ==========================================

def get_dashboard_statistics():

    connection = get_connection()

    try:
        today = datetime.now().strftime("%Y-%m-%d")

        total_students = connection.execute("""
            SELECT COUNT(*) FROM students
        """).fetchone()[0]

        present_students = connection.execute("""
            SELECT COUNT(DISTINCT student_id)
            FROM attendance
            WHERE attendance_date = ?
            AND status = 'Present'
        """, (today,)).fetchone()[0]

        total_faculty = connection.execute("""
            SELECT COUNT(*) FROM faculty
        """).fetchone()[0]

        total_subjects = connection.execute("""
            SELECT COUNT(*) FROM subjects
        """).fetchone()[0]

        absent_students = max(
            total_students - present_students,
            0
        )

        return {
            "total_students": total_students,
            "present_students": present_students,
            "absent_students": absent_students,
            "total_faculty": total_faculty,
            "total_subjects": total_subjects
        }

    finally:
        connection.close()


# ==========================================
# TEST DATABASE
# ==========================================

if __name__ == "__main__":

    initialize_database()

    print("\nDatabase tables:")

    connection = get_connection()

    try:
        tables = connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            ORDER BY name
        """).fetchall()

        for table in tables:
            print("-", table["name"])

    finally:
        connection.close()

