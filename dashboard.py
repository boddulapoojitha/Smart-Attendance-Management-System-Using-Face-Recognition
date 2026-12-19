
import streamlit as st
import pandas as pd

from database import (
    get_dashboard_statistics,
    get_all_students,
    get_all_attendance
)


def show_dashboard():

    st.title("📊 Smart Attendance Dashboard")

    st.write(
        "Welcome to the Smart Attendance Management System."
    )

    st.divider()

    # ==========================================
    # GET DATABASE STATISTICS
    # ==========================================

    try:
        statistics = get_dashboard_statistics()

        students = get_all_students()
        attendance_records = get_all_attendance()

        # ==========================================
        # SUMMARY CARDS
        # ==========================================

        st.subheader("📌 Overall Statistics")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Students",
            statistics.get("total_students", len(students))
        )

        col2.metric(
            "Total Faculty",
            statistics.get("total_faculty", 0)
        )

        col3.metric(
            "Total Subjects",
            statistics.get("total_subjects", 0)
        )

        col4.metric(
            "Total Classes",
            statistics.get("total_classes", 0)
        )

        st.divider()

        # ==========================================
        # ATTENDANCE STATISTICS
        # ==========================================

        st.subheader("📅 Attendance Statistics")

        total_attendance = len(attendance_records)

        present_count = sum(
            1 for record in attendance_records
            if record["status"] == "Present"
        )

        absent_count = sum(
            1 for record in attendance_records
            if record["status"] == "Absent"
        )

        attendance_percentage = (
            (present_count / total_attendance) * 100
            if total_attendance > 0 else 0
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Attendance Records",
            total_attendance
        )

        col2.metric(
            "Present",
            present_count
        )

        col3.metric(
            "Absent",
            absent_count
        )

        st.metric(
            "Overall Attendance Percentage",
            f"{attendance_percentage:.2f}%"
        )

        st.progress(attendance_percentage / 100)

        st.divider()

        # ==========================================
        # ATTENDANCE CHART
        # ==========================================

        st.subheader("📈 Attendance Overview")

        if present_count > 0 or absent_count > 0:

            chart_data = pd.DataFrame({
                "Attendance Status": ["Present", "Absent"],
                "Number of Students": [
                    present_count,
                    absent_count
                ]
            })

            st.bar_chart(
                chart_data.set_index("Attendance Status")
            )

        else:
            st.info("No attendance records available yet.")

        st.divider()

        # ==========================================
        # RECENT STUDENTS
        # ==========================================

        st.subheader("👨‍🎓 Recently Registered Students")

        if students:

            student_data = []

            for student in students[-5:][::-1]:

                student_data.append({
                    "Roll Number": student["roll_number"],
                    "Student Name": student["student_name"],
                    "Department": student["department"],
                    "Year": student["year"],
                    "Section": student["section"]
                })

            st.dataframe(
                pd.DataFrame(student_data),
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No students registered yet.")

        st.divider()

        # ==========================================
        # RECENT ATTENDANCE
        # ==========================================

        st.subheader("📝 Recent Attendance Records")

        if attendance_records:

            recent_records = attendance_records[-10:][::-1]

            attendance_data = []

            for record in recent_records:

                attendance_data.append({
                    "Roll Number": record["roll_number"],
                    "Student Name": record["student_name"],
                    "Subject": record["subject_name"],
                    "Date": record["attendance_date"],
                    "Time": record["attendance_time"],
                    "Status": record["status"]
                })

            st.dataframe(
                pd.DataFrame(attendance_data),
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No attendance records available.")

    except Exception as error:

        st.error(
            f"Unable to load dashboard: {error}"
        )

        st.info(
            "Check database.py and make sure the database is initialized."
        )
