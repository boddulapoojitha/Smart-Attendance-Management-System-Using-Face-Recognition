
import streamlit as st
import pandas as pd

from database import add_subject, get_all_subjects


def subject_management():

    st.title("📚 Subject Management")
    st.write("Add and manage subjects for the Smart Attendance System.")

    st.divider()

    # =====================================
    # ADD NEW SUBJECT
    # =====================================

    st.subheader("➕ Add New Subject")

    with st.form("add_subject_form"):

        subject_code = st.text_input(
            "Subject Code",
            placeholder="Example: CS301"
        )

        subject_name = st.text_input(
            "Subject Name",
            placeholder="Example: Machine Learning"
        )

        department = st.text_input(
            "Department",
            placeholder="Example: CSM"
        )

        semester = st.selectbox(
            "Semester",
            options=[1, 2, 3, 4, 5, 6, 7, 8]
        )

        submit = st.form_submit_button(
            "Add Subject",
            use_container_width=True
        )

        if submit:

            if not subject_code.strip():
                st.error("Please enter the subject code.")

            elif not subject_name.strip():
                st.error("Please enter the subject name.")

            elif not department.strip():
                st.error("Please enter the department.")

            else:
                try:
                    success, message = add_subject(
                        subject_code.strip().upper(),
                        subject_name.strip(),
                        department.strip().upper(),
                        semester
                    )

                    if success:
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)

                except Exception as error:
                    st.error(f"Error adding subject: {error}")

    st.divider()

    # =====================================
    # DISPLAY ALL SUBJECTS
    # =====================================

    st.subheader("📋 Available Subjects")

    try:
        subjects = get_all_subjects()

        if subjects:

            subject_data = []

            for subject in subjects:
                subject_data.append({
                    "Subject Code": subject["subject_code"],
                    "Subject Name": subject["subject_name"],
                    "Department": subject["department"],
                    "Semester": subject["semester"]
                })

            df = pd.DataFrame(subject_data)

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.info(f"Total Subjects: {len(subjects)}")

        else:
            st.warning("No subjects found. Please add a subject.")

    except Exception as error:
        st.error(f"Unable to load subjects: {error}")
