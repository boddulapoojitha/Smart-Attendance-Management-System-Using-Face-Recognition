
import streamlit as st
import pandas as pd
from datetime import datetime

# Import project modules
from settings import APP_TITLE
from database import initialize_database
from admin_login import admin_login
from faculty_login import faculty_login
from student_registration import student_registration
from attendance import mark_attendance
from attendance_report import attendance_report
from subject_management import subject_management
from class_management import class_management
from dashboard import show_dashboard


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Smart Attendance System",
    page_icon="📸",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS
# ==========================================

def load_css():

    st.markdown("""
    <style>

    /* Main Application Background */

    .stApp {
        background-color: #f3f6fb;
        color: #1e293b;
        font-family: "Segoe UI", Arial, sans-serif;
    }

    .main .block-container {
        padding: 2rem 2.5rem;
        max-width: 1500px;
    }

    /* Main Headings */

    h1 {
        color: #12345a !important;
        font-weight: 800 !important;
    }

    h2, h3 {
        color: #174b7a !important;
        font-weight: 700 !important;
    }

    /* Application Header */

    .main-title {
        font-size: 32px;
        font-weight: 800;
        color: #12345a;
        text-align: center;
        padding: 15px 10px 5px 10px;
    }

    .sub-title {
        font-size: 16px;
        color: #64748b;
        text-align: center;
        padding-bottom: 15px;
    }

    /* Sidebar */

    section[data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #102b4e,
            #1c4e80
        );
    }

    section[data-testid="stSidebar"] * {
        color: #ffffff !important;
    }

    section[data-testid="stSidebar"] .stRadio label {
        padding: 10px;
        border-radius: 8px;
        font-weight: 500;
    }

    /* Sidebar Buttons */

    section[data-testid="stSidebar"] .stButton button {
        background-color: #dc2626;
        color: white !important;
        border-radius: 8px;
        border: none;
        width: 100%;
    }

    section[data-testid="stSidebar"] .stButton button:hover {
        background-color: #b91c1c;
    }

    /* Main Buttons */

    .stButton > button,
    .stFormSubmitButton > button {
        background-color: #1769aa;
        color: white !important;
        border: none;
        border-radius: 9px;
        padding: 10px 20px;
        font-weight: 600;
        transition: 0.2s ease;
    }

    .stButton > button:hover,
    .stFormSubmitButton > button:hover {
        background-color: #0d4f85;
        color: white !important;
        border: none;
    }

    /* Input Fields */

    .stTextInput input,
    .stNumberInput input,
    .stDateInput input,
    .stTextArea textarea {
        border-radius: 8px;
        border: 1px solid #cbd5e1;
        background-color: white;
    }

    /* Input Labels */

    .stTextInput label,
    .stSelectbox label,
    .stNumberInput label,
    .stDateInput label,
    .stTextArea label {
        color: #174b7a !important;
        font-weight: 600;
    }

    /* Select Boxes */

    .stSelectbox div[data-baseweb="select"] {
        border-radius: 8px;
    }

    /* Dashboard Metric Cards */

    div[data-testid="stMetric"] {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 3px 12px rgba(20, 50, 80, 0.06);
    }

    div[data-testid="stMetricLabel"] {
        color: #64748b !important;
        font-weight: 600;
    }

    div[data-testid="stMetricValue"] {
        color: #1769aa !important;
        font-weight: 800;
    }

    /* Forms */

    div[data-testid="stForm"] {
        background-color: white;
        padding: 22px;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        box-shadow: 0 3px 12px rgba(20, 50, 80, 0.04);
    }

    /* Data Tables */

    div[data-testid="stDataFrame"] {
        background-color: white;
        border-radius: 10px;
        border: 1px solid #e2e8f0;
        overflow: hidden;
    }

    /* Alerts */

    div[data-testid="stAlert"] {
        border-radius: 9px;
    }

    /* Progress Bar */

    div[data-testid="stProgressBar"] > div > div {
        background-color: #1769aa;
    }

    /* Download Buttons */

    .stDownloadButton > button {
        background-color: #15803d;
        color: white !important;
        border: none;
        border-radius: 8px;
    }

    .stDownloadButton > button:hover {
        background-color: #166534;
    }

    /* Images */

    .stImage img {
        border-radius: 12px;
    }

    /* Divider */

    hr {
        border-color: #dce5ef;
    }

    /* Footer */

    .footer {
        text-align: center;
        color: #64748b;
        font-size: 13px;
        padding: 15px;
        margin-top: 20px;
    }

    /* Responsive Design */

    @media (max-width: 768px) {

        .main .block-container {
            padding: 1rem;
        }

        .main-title {
            font-size: 23px;
        }

        .sub-title {
            font-size: 13px;
        }

    }

    </style>
    """, unsafe_allow_html=True)


# ==========================================
# INITIALIZATION
# ==========================================

load_css()

initialize_database()


# ==========================================
# APPLICATION HEADER
# ==========================================

st.markdown(
    '<div class="main-title">'
    '📸 Smart Attendance Management System'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    'Face Recognition Based Attendance Automation'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# SESSION STATE
# ==========================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "role" not in st.session_state:
    st.session_state.role = None

if "username" not in st.session_state:
    st.session_state.username = None


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🎓 Smart Attendance")
st.sidebar.caption("Attendance Management Portal")

if not st.session_state.logged_in:

    page = st.sidebar.radio(
        "Select Login",
        ["Home", "Admin Login", "Faculty Login"]
    )

else:

    st.sidebar.success(
        f"Welcome {st.session_state.username}"
    )

    if st.session_state.role == "Admin":

        page = st.sidebar.radio(
            "Admin Menu",
            [
                "Dashboard",
                "Student Registration",
                "Face Recognition Attendance",
                "Attendance Reports",
                "Subject Management",
                "Class Management"
            ]
        )

    else:

        page = st.sidebar.radio(
            "Faculty Menu",
            [
                "Dashboard",
                "Student Registration",
                "Face Recognition Attendance",
                "Attendance Reports"
            ]
        )

    if st.sidebar.button("Logout", use_container_width=True):

        st.session_state.logged_in = False
        st.session_state.role = None
        st.session_state.username = None

        st.rerun()


# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    st.subheader("Welcome to Smart Attendance System")

    st.write("""
    This application automates student attendance using
    face detection and face recognition technology.

    Teachers can register students, recognize faces using
    a webcam, mark attendance automatically and generate
    attendance reports.
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.info("📷 Face Recognition")

    with col2:
        st.success("📊 Attendance Reports")

    st.subheader("Main Features")

    st.markdown("""
    - Admin and Faculty Login
    - Student Registration
    - Face Detection Using OpenCV
    - Face Recognition
    - Automatic Attendance
    - Daily and Monthly Reports
    - Subject and Class Management
    """)


# ==========================================
# ADMIN LOGIN
# ==========================================

elif page == "Admin Login":

    st.subheader("🔐 Admin Login")

    if not st.session_state.logged_in:

        if admin_login():

            st.session_state.logged_in = True
            st.session_state.role = "Admin"
            st.session_state.username = "Admin"

            st.success("Admin login successful!")
            st.rerun()


# ==========================================
# FACULTY LOGIN
# ==========================================

elif page == "Faculty Login":

    st.subheader("👨‍🏫 Faculty Login")

    if not st.session_state.logged_in:

        if faculty_login():

            st.session_state.logged_in = True
            st.session_state.role = "Faculty"
            st.session_state.username = "Faculty"

            st.success("Faculty login successful!")
            st.rerun()


# ==========================================
# DASHBOARD
# ==========================================

elif page == "Dashboard":

    st.subheader("📊 Dashboard")

    show_dashboard()


# ==========================================
# STUDENT REGISTRATION
# ==========================================

elif page == "Student Registration":

    st.subheader("👨‍🎓 Student Registration")

    student_registration()


# ==========================================
# FACE RECOGNITION ATTENDANCE
# ==========================================

elif page == "Face Recognition Attendance":

    st.subheader("📸 Face Recognition Attendance")

    mark_attendance()


# ==========================================
# ATTENDANCE REPORTS
# ==========================================

elif page == "Attendance Reports":

    st.subheader("📋 Attendance Reports")

    attendance_report()


# ==========================================
# SUBJECT MANAGEMENT
# ==========================================

elif page == "Subject Management":

    st.subheader("📚 Subject Management")

    subject_management()


# ==========================================
# CLASS MANAGEMENT
# ==========================================

elif page == "Class Management":

    st.subheader("🏫 Class Management")

    class_management()


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    '<div class="footer">'
    'Smart Attendance Management System | '
    'Developed using Python, Streamlit and OpenCV'
    '</div>',
    unsafe_allow_html=True
)

