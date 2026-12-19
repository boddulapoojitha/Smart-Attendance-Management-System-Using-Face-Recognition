
import streamlit as st
import cv2
from pathlib import Path

from database import add_student, get_student_by_roll
from helper import (
    validate_student_details,
    validate_email,
    validate_phone,
    detect_face,
    save_student_image
)


# ==========================================
# STUDENT REGISTRATION PAGE
# ==========================================

def student_registration():

    st.title("🎓 Student Registration")

    st.write(
        "Register student details and capture their face image."
    )

    st.divider()

    # --------------------------------------
    # STUDENT DETAILS FORM
    # --------------------------------------

    with st.form("student_registration_form"):

        col1, col2 = st.columns(2)

        with col1:

            roll_number = st.text_input(
                "Roll Number",
                placeholder="Example: 22CS001"
            )

            student_name = st.text_input(
                "Student Name",
                placeholder="Enter student name"
            )

            department = st.selectbox(
                "Department",
                [
                    "Computer Science",
                    "CSM",
                    "CSE",
                    "ECE",
                    "EEE",
                    "Mechanical",
                    "Civil"
                ]
            )

            year = st.selectbox(
                "Academic Year",
                [
                    "1st Year",
                    "2nd Year",
                    "3rd Year",
                    "4th Year"
                ]
            )

        with col2:

            section = st.selectbox(
                "Section",
                ["A", "B", "C", "D"]
            )

            email = st.text_input(
                "Email Address",
                placeholder="student@example.com"
            )

            phone = st.text_input(
                "Phone Number",
                placeholder="Enter phone number"
            )

        st.info(
            "Please capture a clear face image after submitting "
            "the student details."
        )

        submit_button = st.form_submit_button(
            "Register Student",
            use_container_width=True
        )

    # --------------------------------------
    # PROCESS REGISTRATION
    # --------------------------------------

    if submit_button:

        valid, message = validate_student_details(
            roll_number,
            student_name,
            department,
            year
        )

        if not valid:

            st.error(message)
            return

        if email and not validate_email(email):

            st.error("Please enter a valid email address.")
            return

        if phone and not validate_phone(phone):

            st.error("Please enter a valid phone number.")
            return

        existing_student = get_student_by_roll(
            roll_number.strip()
        )

        if existing_student:

            st.error("This roll number is already registered.")
            return

        # Store student details temporarily
        st.session_state.pending_student = {
            "roll_number": roll_number.strip(),
            "student_name": student_name.strip(),
            "department": department,
            "year": year,
            "section": section,
            "email": email.strip(),
            "phone": phone.strip()
        }

        st.success(
            "Student details validated. Now capture the face image below."
        )

    # --------------------------------------
    # WEBCAM FACE CAPTURE
    # --------------------------------------

    if "pending_student" in st.session_state:

        st.divider()

        st.subheader("📸 Capture Student Face")

        camera_image = st.camera_input(
            "Take a clear student photograph"
        )

        if camera_image is not None:

            file_bytes = camera_image.getvalue()

            import numpy as np

            image_array = np.frombuffer(
                file_bytes,
                dtype=np.uint8
            )

            image = cv2.imdecode(
                image_array,
                cv2.IMREAD_COLOR
            )

            if image is None:

                st.error("Unable to read captured image.")

            else:

                faces = detect_face(image)

                if len(faces) == 0:

                    st.error(
                        "No face detected. Please capture again."
                    )

                elif len(faces) > 1:

                    st.warning(
                        "Multiple faces detected. Capture only one student."
                    )

                else:

                    x, y, w, h = faces[0]

                    face_image = image[
                        y:y+h,
                        x:x+w
                    ]

                    st.image(
                        cv2.cvtColor(
                            face_image,
                            cv2.COLOR_BGR2RGB
                        ),
                        caption="Detected Student Face",
                        width=250
                    )

                    if st.button(
                        "Save Student Registration",
                        use_container_width=True
                    ):

                        student = st.session_state.pending_student

                        image_path = save_student_image(
                            student["roll_number"],
                            face_image
                        )

                        if image_path is None:

                            st.error("Unable to save student face image.")
                            return

                        success, message = add_student(
                            roll_number=student["roll_number"],
                            student_name=student["student_name"],
                            department=student["department"],
                            year=student["year"],
                            section=student["section"],
                            email=student["email"],
                            phone=student["phone"],
                            face_image=image_path
                        )

                        if success:

                            st.success(
                                f"Student {student['student_name']} registered successfully!"
                            )

                            st.session_state.pop(
                                "pending_student",
                                None
                            )

                            st.rerun()

                        else:

                            Path(image_path).unlink(missing_ok=True)

                            st.error(message)

    # --------------------------------------
    # REGISTERED STUDENTS
    # --------------------------------------

    st.divider()

    st.subheader("📋 Registered Students")

    from database import get_all_students

    students = get_all_students()

    if students:

        student_data = []

        for student in students:

            student_data.append({
                "Roll Number": student["roll_number"],
                "Name": student["student_name"],
                "Department": student["department"],
                "Year": student["year"],
                "Section": student["section"],
                "Email": student["email"]
            })

        st.dataframe(
            student_data,
            use_container_width=True,
            hide_index=True
        )

        st.success(
            f"Total Registered Students: {len(students)}"
        )

    else:

        st.info("No students registered yet.")
