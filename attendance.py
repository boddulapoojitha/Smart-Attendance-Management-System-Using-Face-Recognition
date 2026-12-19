
import streamlit as st
import cv2
import numpy as np
from datetime import datetime

from database import (
    get_all_students,
    get_all_subjects,
    mark_student_attendance,
    get_student_by_roll
)

from face_detection import detect_faces, extract_face

from face_recognition_module import (
    recognize_face,
    train_face_recognizer,
    is_model_trained
)


# ==========================================
# ATTENDANCE PAGE
# ==========================================

def mark_attendance():

    st.title("Face Recognition Attendance System")

    st.write(
        "Capture a student's face to identify the student "
        "and mark attendance automatically."
    )

    st.divider()

    # ======================================
    # MODEL TRAINING
    # ======================================

    st.subheader("Face Recognition Model")

    if st.button("Train Face Recognition Model"):

        with st.spinner("Training face recognition model..."):

            success, message = train_face_recognizer()

            if success:
                st.success(message)
            else:
                st.error(message)

    if is_model_trained():
        st.success("Face recognition model is available.")
    else:
        st.warning(
            "Face recognition model is not trained. "
            "Register students and train the model first."
        )

    st.divider()

    # ======================================
    # SUBJECT SELECTION
    # ======================================

    st.subheader("Attendance Details")

    subjects = get_all_subjects()

    subject_options = {
        "No Subject": None
    }

    for subject in subjects:
        subject_options[
            f"{subject['subject_code']} - {subject['subject_name']}"
        ] = subject["id"]

    selected_subject = st.selectbox(
        "Select Subject",
        list(subject_options.keys())
    )

    subject_id = subject_options[selected_subject]

    marked_by = st.text_input(
        "Faculty Name",
        value=st.session_state.get("username", "Faculty")
    )

    st.divider()

    # ======================================
    # CAMERA INPUT
    # ======================================

    st.subheader("Student Face Capture")

    camera_image = st.camera_input(
        "Capture Student Face"
    )

    if camera_image is not None:

        file_bytes = np.asarray(
            bytearray(camera_image.getvalue()),
            dtype=np.uint8
        )

        image = cv2.imdecode(
            file_bytes,
            cv2.IMREAD_COLOR
        )

        if image is None:
            st.error("Unable to read camera image.")
            return

        # ==================================
        # DETECT FACE
        # ==================================

        faces = detect_faces(image)

        if len(faces) == 0:

            st.error("No face detected. Please try again.")

            return

        if len(faces) > 1:

            st.warning(
                "Multiple faces detected. "
                "Please capture only one student."
            )

            return

        # ==================================
        # EXTRACT FACE
        # ==================================

        face_image = extract_face(
            image,
            faces[0]
        )

        st.image(
            face_image,
            caption="Detected Student Face",
            width=250
        )

        # ==================================
        # RECOGNIZE FACE
        # ==================================

        if not is_model_trained():

            st.error(
                "Please train the face recognition model first."
            )

            return

        if st.button("Recognize and Mark Attendance"):

            with st.spinner("Recognizing student..."):

                roll_number, confidence = recognize_face(
                    face_image
                )

            if roll_number is None:

                st.error(
                    "Student not recognized. "
                    "Please register the student or capture again."
                )

                if confidence is not None:
                    st.caption(
                        f"Recognition distance: {confidence:.2f}"
                    )

                return

            # ==================================
            # GET STUDENT DETAILS
            # ==================================

            student = get_student_by_roll(roll_number)

            if student is None:

                st.error("Student record not found.")

                return

            st.success("Student recognized successfully!")

            st.write("**Student Name:**", student["student_name"])
            st.write("**Roll Number:**", student["roll_number"])
            st.write("**Department:**", student["department"])
            st.write("**Year:**", student["year"])
            st.write("**Section:**", student["section"])

            st.caption(
                f"Recognition distance: {confidence:.2f}"
            )

            # ==================================
            # MARK ATTENDANCE
            # ==================================

            success, message = mark_student_attendance(
                student_id=student["id"],
                subject_id=subject_id,
                marked_by=marked_by.strip() or "Faculty"
            )

            if success:

                st.success(message)

                st.balloons()

            else:

                st.warning(message)

    st.divider()

    # ======================================
    # TODAY'S ATTENDANCE
    # ======================================

    st.subheader("Registered Students")

    students = get_all_students()

    if students:

        st.dataframe(
            [
                {
                    "Roll Number": student["roll_number"],
                    "Student Name": student["student_name"],
                    "Department": student["department"],
                    "Year": student["year"],
                    "Section": student["section"]
                }
                for student in students
            ],
            use_container_width=True
        )

    else:

        st.info("No students registered yet.")
