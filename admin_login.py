
import streamlit as st

from settings import ADMIN_USERNAME, ADMIN_PASSWORD


# ==========================================
# ADMIN LOGIN
# ==========================================

def admin_login():

    st.subheader("Admin Authentication")

    with st.form("admin_login_form"):

        username = st.text_input(
            "Admin Username",
            placeholder="Enter admin username"
        )

        password = st.text_input(
            "Admin Password",
            type="password",
            placeholder="Enter admin password"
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
            username.strip() == ADMIN_USERNAME
            and password == ADMIN_PASSWORD
        ):

            st.session_state.admin_authenticated = True

            st.success("Admin login successful!")

            return True

        else:

            st.error("Incorrect Admin Username or Password.")

            return False

    return False


# ==========================================
# ADMIN LOGOUT
# ==========================================

def admin_logout():

    st.session_state.admin_authenticated = False

    st.session_state.logged_in = False

    st.session_state.role = None

    st.session_state.username = None

    st.success("Admin logged out successfully.")

    st.rerun()


# ==========================================
# CHECK ADMIN LOGIN STATUS
# ==========================================

def is_admin_logged_in():

    return st.session_state.get(
        "admin_authenticated",
        False
    )
