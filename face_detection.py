
import cv2
import streamlit as st
import numpy as np

from settings import FACE_IMAGE_WIDTH, FACE_IMAGE_HEIGHT


# ==========================================
# LOAD HAAR CASCADE
# ==========================================

def load_face_detector():
    """Load OpenCV Haar Cascade face detector."""

    cascade_path = (
        cv2.data.haarcascades
        + "haarcascade_frontalface_default.xml"
    )

    face_cascade = cv2.CascadeClassifier(cascade_path)

    if face_cascade.empty():
        raise RuntimeError(
            "Unable to load Haar Cascade face detector."
        )

    return face_cascade


# ==========================================
# DETECT FACES
# ==========================================

def detect_faces(image):
    """Detect faces in an image."""

    if image is None:
        return []

    if len(image.shape) == 3:
        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )
    else:
        gray = image.copy()

    face_cascade = load_face_detector()

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(50, 50)
    )

    return faces


# ==========================================
# DRAW RECTANGLES AROUND FACES
# ==========================================

def draw_face_rectangles(image, faces):
    """Draw rectangles around detected faces."""

    output_image = image.copy()

    for index, (x, y, w, h) in enumerate(faces):

        cv2.rectangle(
            output_image,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            output_image,
            f"Face {index + 1}",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

    return output_image


# ==========================================
# EXTRACT FACE
# ==========================================

def extract_face(image, face_coordinates):
    """Extract and preprocess a detected face."""

    x, y, w, h = face_coordinates

    face = image[y:y+h, x:x+w]

    if face.size == 0:
        return None

    if len(face.shape) == 3:

        gray_face = cv2.cvtColor(
            face,
            cv2.COLOR_BGR2GRAY
        )

    else:

        gray_face = face.copy()

    resized_face = cv2.resize(
        gray_face,
        (FACE_IMAGE_WIDTH, FACE_IMAGE_HEIGHT)
    )

    resized_face = cv2.equalizeHist(resized_face)

    return resized_face


# ==========================================
# PROCESS IMAGE
# ==========================================

def process_face_image(image):
    """Detect faces and return processed image and face data."""

    faces = detect_faces(image)

    output_image = draw_face_rectangles(
        image,
        faces
    )

    face_images = []

    for coordinates in faces:

        face_image = extract_face(
            image,
            coordinates
        )

        if face_image is not None:
            face_images.append(face_image)

    return output_image, faces, face_images


# ==========================================
# WEBCAM FACE DETECTION PAGE
# ==========================================

def face_detection_page():

    st.title("📸 Face Detection")

    st.write(
        "Capture a photograph or upload an image to detect faces."
    )

    camera_image = st.camera_input(
        "Capture an image using webcam"
    )

    uploaded_image = st.file_uploader(
        "Or upload an image",
        type=["jpg", "jpeg", "png"]
    )

    selected_image = camera_image or uploaded_image

    if selected_image is not None:

        file_bytes = selected_image.getvalue()

        image_array = np.frombuffer(
            file_bytes,
            dtype=np.uint8
        )

        image = cv2.imdecode(
            image_array,
            cv2.IMREAD_COLOR
        )

        if image is None:

            st.error("Unable to read the image.")

            return

        output_image, faces, face_images = process_face_image(
            image
        )

        st.subheader("Detection Result")

        st.image(
            cv2.cvtColor(
                output_image,
                cv2.COLOR_BGR2RGB
            ),
            caption="Detected Faces",
            use_container_width=True
        )

        if len(faces) > 0:

            st.success(
                f"{len(faces)} face(s) detected successfully."
            )

            st.subheader("Extracted Face Images")

            columns = st.columns(min(len(face_images), 3))

            for index, face_image in enumerate(face_images):

                with columns[index % len(columns)]:

                    st.image(
                        face_image,
                        caption=f"Face {index + 1}",
                        width=180
                    )

        else:

            st.warning(
                "No faces detected. Try another clear image."
            )


# ==========================================
# CAMERA IMAGE PROCESSING
# ==========================================

def detect_face_from_camera():

    camera_image = st.camera_input(
        "Capture student face"
    )

    if camera_image is None:
        return None

    image_array = np.frombuffer(
        camera_image.getvalue(),
        dtype=np.uint8
    )

    image = cv2.imdecode(
        image_array,
        cv2.IMREAD_COLOR
    )

    if image is None:
        return None

    faces = detect_faces(image)

    if len(faces) == 0:

        st.error("No face detected.")

        return None

    if len(faces) > 1:

        st.warning("Multiple faces detected.")

        return None

    face_image = extract_face(
        image,
        faces[0]
    )

    st.success("One face detected successfully.")

    return face_image
