
import streamlit as st
import pandas as pd

from datetime import datetime, date

from database import (
    get_all_attendance,
    get_attendance_by_date,
    get_all_students,
    get_student_attendance
)


# ==========================================
# CONVERT DATABASE RECORDS TO DATAFRAME
# ==========================================

def create_attendance_dataframe(records):

    if not records:
        return pd.DataFrame()

    return pd.DataFrame([
        dict(record) for record in records
    ])


# ==========================================
# DAILY ATTENDANCE REPORT
# ==========================================

def daily_attendance_report():

    st.subheader("Daily Attendance Report")

    selected_date = st.date_input(
        "Select Attendance Date",
        value=date.today(),
        key="daily_report_date"
    )

    records = get_attendance_by_date(
        selected_date.strftime("%Y-%m-%d")
    )

    df = create_attendance_dataframe(records)

    if df.empty:
        st.info("No attendance records found for this date.")
        return

    total_present = len(df)

    col1, col2 = st.columns(2)

    col1.metric("Total Present", total_present)
    col2.metric("Attendance Date", selected_date.strftime("%d-%m-%Y"))

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Daily Report",
        data=csv_data,
        file_name=f"daily_attendance_{selected_date}.csv",
        mime="text/csv"
    )


# ==========================================
# MONTHLY ATTENDANCE REPORT
# ==========================================

def monthly_attendance_report():

    st.subheader("Monthly Attendance Report")

    selected_month = st.selectbox(
        "Select Month",
        list(range(1, 13)),
        index=date.today().month - 1,
        format_func=lambda month: datetime(
            2000, month, 1
        ).strftime("%B"),
        key="monthly_report_month"
    )

    selected_year = st.number_input(
        "Select Year",
        min_value=2000,
        max_value=2100,
        value=date.today().year,
        step=1,
        key="monthly_report_year"
    )

    records = get_all_attendance()

    df = create_attendance_dataframe(records)

    if df.empty:
        st.info("No attendance records available.")
        return

    df["attendance_date"] = pd.to_datetime(
        df["attendance_date"],
        errors="coerce"
    )

    monthly_df = df[
        (df["attendance_date"].dt.month == selected_month) &
        (df["attendance_date"].dt.year == selected_year)
    ]

    if monthly_df.empty:
        st.info("No attendance records found for this month.")
        return

    monthly_df["attendance_date"] = (
        monthly_df["attendance_date"].dt.strftime("%Y-%m-%d")
    )

    total_records = len(monthly_df)

    st.metric("Total Attendance Records", total_records)

    st.dataframe(
        monthly_df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = monthly_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Monthly Report",
        data=csv_data,
        file_name=f"monthly_attendance_{selected_year}_{selected_month}.csv",
        mime="text/csv"
    )


# ==========================================
# STUDENT-WISE ATTENDANCE REPORT
# ==========================================

def student_attendance_report():

    st.subheader("Student-wise Attendance Report")

    students = get_all_students()

    if not students:
        st.info("No students registered yet.")
        return

    student_options = {
        f"{student['roll_number']} - {student['student_name']}":
        student["id"]
        for student in students
    }

    selected_student = st.selectbox(
        "Select Student",
        list(student_options.keys())
    )

    student_id = student_options[selected_student]

    records = get_student_attendance(student_id)

    df = create_attendance_dataframe(records)

    if df.empty:
        st.info("No attendance records found for this student.")
        return

    present_count = sum(
        1 for record in records
        if record["status"] == "Present"
    )

    total_count = len(records)

    percentage = (
        (present_count / total_count) * 100
        if total_count > 0 else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Classes", total_count)
    col2.metric("Present", present_count)
    col3.metric("Attendance Percentage", f"{percentage:.2f}%")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Student Report",
        data=csv_data,
        file_name="student_attendance_report.csv",
        mime="text/csv"
    )


# ==========================================
# ALL ATTENDANCE REPORT
# ==========================================

def all_attendance_report():

    st.subheader("Complete Attendance Records")

    records = get_all_attendance()

    df = create_attendance_dataframe(records)

    if df.empty:
        st.info("No attendance records available.")
        return

    st.metric("Total Attendance Records", len(df))

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download All Attendance",
        data=csv_data,
        file_name="complete_attendance_report.csv",
        mime="text/csv"
    )


# ==========================================
# MAIN ATTENDANCE REPORT PAGE
# ==========================================

def attendance_report():

    st.title("Attendance Reports")

    st.write(
        "View and download student attendance reports."
    )

    st.divider()

    report_type = st.selectbox(
        "Select Report Type",
        [
            "Daily Attendance",
            "Monthly Attendance",
            "Student-wise Attendance",
            "All Attendance Records"
        ]
    )

    st.divider()

    if report_type == "Daily Attendance":

        daily_attendance_report()

    elif report_type == "Monthly Attendance":

        monthly_attendance_report()

    elif report_type == "Student-wise Attendance":

        student_attendance_report()

    elif report_type == "All Attendance Records":

        all_attendance_report()
