
import streamlit as st
import pandas as pd

from database import add_class, get_all_classes


def class_management():

    st.title("🏫 Class Management")
    st.write("Add and manage student classes and sections.")

    st.divider()

    # =====================================
    # ADD NEW CLASS
    # =====================================

    st.subheader("➕ Add New Class")

    with st.form("add_class_form"):

        class_name = st.text_input(
            "Class Name",
            placeholder="Example: CSM"
        )

        department = st.text_input(
            "Department",
            placeholder="Example: CSM"
        )

        year = st.selectbox(
            "Academic Year",
            options=[1, 2, 3, 4]
        )

        section = st.selectbox(
            "Section",
            options=["A", "B", "C", "D"]
        )

        submit = st.form_submit_button(
            "Add Class",
            use_container_width=True
        )

        if submit:

            if not class_name.strip():
                st.error("Please enter the class name.")

            elif not department.strip():
                st.error("Please enter the department.")

            else:
                try:
                    success, message = add_class(
                        class_name.strip(),
                        department.strip().upper(),
                        year,
                        section
                    )

                    if success:
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)

                except Exception as error:
                    st.error(f"Error adding class: {error}")

    st.divider()

    # =====================================
    # DISPLAY ALL CLASSES
    # =====================================

    st.subheader("📋 Available Classes")

    try:
        classes = get_all_classes()

        if classes:

            class_data = []

            for item in classes:
                class_data.append({
                    "Class Name": item["class_name"],
                    "Department": item["department"],
                    "Year": item["year"],
                    "Section": item["section"]
                })

            df = pd.DataFrame(class_data)

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.info(f"Total Classes: {len(classes)}")

        else:
            st.warning("No classes found. Please add a class.")

    except Exception as error:
        st.error(f"Unable to load classes: {error}")
