
import streamlit as st

from settings import FACULTY_USERNAME, FACULTY_PASSWORD


# ==========================================
# FACULTY LOGIN
# ==========================================

def faculty_login():

    st.subheader("Faculty Authentication")

    with st.form("faculty_login_form"):

        username = st.text_input(
            "Faculty Username",
            placeholder="Enter faculty username"
        )

        password = st.text_input(
            "Faculty Password",
            type="password",
            placeholder="Enter faculty password"
        )

        login_button = st.form_submit_button(
            "Login",
            use_container_width=True
        )

    if login_button:

        if not username.strip() or not password:

            st.warning("Please enter username and password.")

            return False

        if (
            username.strip() == FACULTY_USERNAME
            and password == FACULTY_PASSWORD
        ):

            st.session_state.faculty_authenticated = True

            st.success("Faculty login successful!")

            return True

        else:

            st.error("Incorrect Faculty Username or Password.")

            return False

    return False


# ==========================================
# FACULTY LOGOUT
# ==========================================

def faculty_logout():

    st.session_state.faculty_authenticated = False

    st.session_state.logged_in = False

    st.session_state.role = None

    st.session_state.username = None

    st.success("Faculty logged out successfully.")

    st.rerun()


# ==========================================
# CHECK FACULTY LOGIN STATUS
# ==========================================

def is_faculty_logged_in():

    return st.session_state.get(
        "faculty_authenticated",
        False
    )
