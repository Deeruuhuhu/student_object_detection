import streamlit as st
import pandas as pd

from auth import register_user, login_user
from detect import detect_image, detect_video, detect_webcam
from analysis import evaluate_model, confusion_matrix_to_dataframe


# PAGE SETTINGS
st.set_page_config(
    page_title="Student Object Detection System",
    layout="wide"
)

st.title("🎯 Student Custom Object Detection System")
st.subheader("YOLO Detection for Helmet, ID Card, Mobile Phone, Bottle, Mask")


# SESSION
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# LOGIN / REGISTER
if not st.session_state.logged_in:

    menu = st.sidebar.selectbox(
        "Menu",
        ["Login", "Register"]
    )

    # REGISTER
    if menu == "Register":

        st.header("Create New Account")

        new_username = st.text_input("Username")
        new_password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Register"):

            if register_user(new_username, new_password):
                st.success("Registration Successful! Please Login.")
            else:
                st.error("Username already exists.")

    # LOGIN
    elif menu == "Login":

        st.header("Login")

        username = st.text_input("Username")
        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login"):

            if login_user(username, password):
                st.session_state.logged_in = True
                st.success("Login Successful!")
                st.rerun()
            else:
                st.error("Invalid Username or Password")


# MAIN DASHBOARD
else:

    st.sidebar.success("Logged In")

    app_mode = st.sidebar.selectbox(
        "Choose Detection Mode",
        [
            "Live Webcam",
            "Image Upload",
            "Video Upload",
            "Accuracy Analysis",
            "Logout"
        ]
    )

    # LOGOUT
    if app_mode == "Logout":
        st.session_state.logged_in = False
        st.rerun()


    # LIVE WEBCAM
    elif app_mode == "Live Webcam":

        st.header("📷 Live Webcam Detection")

        run = st.checkbox("Start Webcam")

        FRAME_WINDOW = st.image([])

        if run:
            for frame in detect_webcam():
                FRAME_WINDOW.image(
                    frame,
                    channels="BGR"
                )


    # IMAGE UPLOAD
    elif app_mode == "Image Upload":

        st.header("🖼 Upload Image")

        uploaded_file = st.file_uploader(
            "Choose an image...",
            type=["jpg", "jpeg", "png"]
        )

        if uploaded_file is not None:

            st.image(
                uploaded_file,
                caption="Uploaded Image",
                use_container_width=True
            )

            if st.button("Detect Objects"):

                detected_image, detected_objects = detect_image(uploaded_file)

                st.image(
                    detected_image,
                    caption="Detection Result",
                    channels="BGR",
                    use_container_width=True
                )

                st.subheader("Detected Objects")
                st.dataframe(
                    pd.DataFrame(detected_objects)
                )


    # VIDEO UPLOAD
    elif app_mode == "Video Upload":

        st.header("🎥 Upload Video")

        uploaded_video = st.file_uploader(
            "Choose a video...",
            type=["mp4", "avi", "mov"]
        )

        if uploaded_video is not None:

            st.video(uploaded_video)

            if st.button("Run Video Detection"):

                FRAME_WINDOW = st.image([])

                for frame in detect_video(uploaded_video):
                    FRAME_WINDOW.image(
                        frame,
                        channels="BGR"
                    )


    # ACCURACY ANALYSIS
    elif app_mode == "Accuracy Analysis":

        st.header("📊 Accuracy Analysis")

        actual = st.text_area(
            "Actual Labels (comma-separated)",
            "helmet,id_card,mask,mobile_phone"
        )

        predicted = st.text_area(
            "Predicted Labels (comma-separated)",
            "helmet,id_card,bottle,mobile_phone"
        )

        if st.button("Analyze"):

            y_true = [x.strip() for x in actual.split(",")]
            y_pred = [x.strip() for x in predicted.split(",")]

            results = evaluate_model(
                y_true,
                y_pred
            )

            st.subheader("Performance Metrics")
            st.write(f"Precision: {results['Precision']}%")
            st.write(f"Recall: {results['Recall']}%")
            st.write(f"F1 Score: {results['F1 Score']}%")

            st.subheader("Confusion Matrix")

            class_names = sorted(
                list(set(y_true + y_pred))
            )

            cm_df = confusion_matrix_to_dataframe(
                results["Confusion Matrix"],
                class_names
            )

            st.dataframe(cm_df)
