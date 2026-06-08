
import streamlit as st
import cv2
import numpy as np
from io import BytesIO
from PIL import Image
import zipfile

from image_processing import (
    flip_image,
    adjust_brightness,
    clahe_enhancement,
    gaussian_blur,
    optic_disc_segmentation,
    vessel_inpainting,
)

# --------------------- SESSION STATE INIT ---------------------
if "upload_mode" not in st.session_state:
    st.session_state.upload_mode = "Single Image"

if "filter_option" not in st.session_state:
    st.session_state.filter_option = "None"

# --------------------- IMAGE DISPLAY + DOWNLOAD ---------------------
def display_before_after(original_images, processed_images, filter_name, unique_key):
    zip_buffer = BytesIO()

    with zipfile.ZipFile(zip_buffer, "a", zipfile.ZIP_DEFLATED) as zip_file:
        for i in range(len(processed_images)):
            img_pil = Image.fromarray(processed_images[i])
            img_byte_arr = BytesIO()
            img_pil.save(img_byte_arr, format='PNG')
            img_byte_arr.seek(0)

            zip_file.writestr(f"{filter_name}image{i+1}.png", img_byte_arr.read())

    zip_buffer.seek(0)

    # Show "Download All" button before individual images
    if len(processed_images) > 1:
        st.download_button(
            label="⬇ Download All Processed Images (ZIP)",
            data=zip_buffer,
            file_name=f"{filter_name}_images.zip",
            mime="application/zip",
            key=f"{unique_key}_zip"
        )

    # Now show individual before/after images with download buttons
    for i in range(len(processed_images)):
        col1, col2 = st.columns(2)

        with col1:
            st.image(original_images[i], caption=f"Original Image {i+1}", width=250)

        with col2:
            st.image(processed_images[i], caption=f"{filter_name} Result {i+1}", width=250)

            img_pil = Image.fromarray(processed_images[i])
            img_byte_arr = BytesIO()
            img_pil.save(img_byte_arr, format='PNG')
            img_byte_arr.seek(0)

            st.download_button(
                label="Download",
                data=img_byte_arr,
                file_name=f"{filter_name}image{i+1}.png",
                mime="image/png",
                key=f"{unique_key}_{i}"
            )


# --------------------- IMAGE READER ---------------------
def read_image(uploaded_file):
    img = Image.open(uploaded_file).convert("RGB")
    img = np.array(img)
    return img

# --------------------- APP UI ---------------------
st.title("Preprocessing of Retinal Fundus Images")

# Inject CSS with updated styling
st.markdown("""
<style>
.filters-wrapper {
    margin-top: 15px;
    margin-bottom: 15px;
}
.filters-header {
    font-size: 1.5em;
    font-weight: 600;
    margin-bottom: 15px;
    color: #f2f2f2;
    text-align: left;
}
.filters-container {
    display: flex;
    flex-wrap: wrap;
    gap: 20px;
}
.column {
    flex: 1;
    min-width: 300px;
    display: flex;
    flex-direction: column;
    gap: 15px;
}
.filter-box {
    background: linear-gradient(135deg, #303846, #1D2631);
    color: #e2e8f0;
    border: 1px solid #475569;
    border-radius: 12px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.25);
    overflow: hidden;
    padding: 16px 20px;
    font-weight: 600;
    font-family: 'Segoe UI', sans-serif;
    cursor: pointer;
    transition: all 0.3s ease;
    position: relative;
}
.filter-box:hover {
    transform: translateY(-5px);
    background: linear-gradient(135deg, #323e50, #1f2a37);
    border-left: 4px solid #60a5fa;
    box-shadow: 0 6px 16px rgba(0, 0, 0, 0.35);
}
.filter-description {
    font-size: 0.85em;
    font-weight: normal;
    margin-top: 8px;
    color: #94a3b8;
    line-height: 1.5;
    display: none;
}
.filter-box:hover .filter-description {
    display: block;
}
.filter-icon {
    font-size: 18px;
    margin-right: 8px;
    color: #60a5fa;
    display: inline-block;
    vertical-align: middle;
}
.divider-line {
    margin-top: 25px;
    margin-bottom: 25px;
    border-top: 1px solid #334155;
}
</style>
""", unsafe_allow_html=True)

# Update the HTML for the filter cards with icons
st.markdown("""
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
<div class="filters-wrapper">
    <div class="filters-header">Available Features</div>
    <div class="filters-container">
        <div class="column">
            <div class="filter-box">
                <i class="fas fa-arrows-alt-h filter-icon"></i> Flip Image
                <div class="filter-description">
                    Horizontally flips the image. Useful for correcting mirrored fundus scans or creating data augmentation for training models.
                </div>
            </div>
            <div class="filter-box">
                <i class="fas fa-sun filter-icon"></i> Adjust Brightness
                <div class="filter-description">
                    Enhances brightness in dim or underexposed fundus images. This helps highlight retinal structures more clearly for analysis or diagnosis.
                </div>
            </div>
            <div class="filter-box">
                <i class="fas fa-adjust filter-icon"></i> CLAHE Enhancement
                <div class="filter-description">
                    Contrast Limited Adaptive Histogram Equalization boosts local contrast and detail visibility, especially in poorly illuminated or low-contrast images.
                </div>
            </div>
        </div>
        <div class="column">
            <div class="filter-box">
                <i class="fas fa-tint filter-icon"></i> Gaussian Blur
                <div class="filter-description">
                    Applies a soft blur to reduce image noise and detail. Ideal preprocessing step for segmentation or highlighting larger structures.
                </div>
            </div>
            <div class="filter-box">
                <i class="fas fa-eye filter-icon"></i> Optic Disc Segmentation
                <div class="filter-description">
                    Automatically detects and outlines the optic disc. Important for identifying optic nerve abnormalities or glaucoma indicators.
                </div>
            </div>
            <div class="filter-box">
                <i class="fas fa-paint-brush filter-icon"></i> Vessel Inpainting
                <div class="filter-description">
                    Removes retinal vessels via smart inpainting techniques. Helps isolate non-vascular structures such as lesions, macula, or optic disc.
                </div>
            </div>
        </div>
    </div>
    <div class="divider-line"></div>
</div>
""", unsafe_allow_html=True)

# --------------------- FILE UPLOAD MODE ---------------------
upload_mode = st.radio(
    "Choose upload mode:",
    ["Single Image", "Multiple Images", "ZIP Folder Upload"],
    key="upload_mode_radio"
)

# Reset stored upload mode and filter if changed
if upload_mode != st.session_state.upload_mode:
    st.session_state.upload_mode = upload_mode
    st.session_state.filter_option = "None"

uploaded_files = []  
files_are_ready = False # This will hold image data as np.arrays

def read_image_from_bytes(file_bytes):
    img = Image.open(file_bytes).convert("RGB")
    return np.array(img)

if upload_mode == "Single Image":
    uploaded_file = st.file_uploader("Upload a single image", type=["png", "jpg", "jpeg"])
    if uploaded_file:
        uploaded_files = [uploaded_file]
        files_are_ready = False

elif upload_mode == "Multiple Images":
    files = st.file_uploader(
        "Upload multiple images",
        type=["png", "jpg", "jpeg"],
        accept_multiple_files=True
    )
    if files:
        uploaded_files = files
        files_are_ready = False

elif upload_mode == "ZIP Folder Upload":
    zip_file = st.file_uploader("Upload a ZIP file containing images", type=["zip"])
    if zip_file:
        with zipfile.ZipFile(zip_file) as z:
            image_names = [f for f in z.namelist() if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
            for name in image_names:
                with z.open(name) as file:
                    try:
                        img_bytes = BytesIO(file.read())
                        uploaded_files.append(img_bytes)
                    except Exception as e:
                        st.warning(f"Could not read image: {name} — {e}")
        files_are_ready = False




# --------------------- FILTER DROPDOWN ---------------------
filter_option = st.selectbox(
    "Select an image filter:",
    ["None", "Flip Image", "Adjust Brightness", "CLAHE Enhancement", "Gaussian Blur", "Optic Disc Segmentation", "Vessel Inpainting"],
    key="filter_option"
)

# --------------------- IMAGE PROCESSING ---------------------
if uploaded_files:
    # Check whether images are already NumPy arrays or need reading
    if files_are_ready:
        original_images = uploaded_files
    else:
        original_images = [read_image(file) for file in uploaded_files if file is not None]

    if st.session_state.filter_option == "None":
        for i, img in enumerate(original_images):
            st.image(img, caption=f"Original Image {i+1}", width=250)
    else:
        # Map of filter functions
        filter_map = {
            "Flip Image": flip_image,
            "Adjust Brightness": adjust_brightness,
            "CLAHE Enhancement": clahe_enhancement,
            "Gaussian Blur": gaussian_blur,
            "Optic Disc Segmentation": optic_disc_segmentation,
            "Vessel Inpainting": vessel_inpainting
        }

        processed_images = []
        for i, img in enumerate(original_images):
            try:
                # Apply selected filter
                processed_img = filter_map[st.session_state.filter_option](img)

                if processed_img is None:
                    st.warning(f"Image {i+1}: {st.session_state.filter_option} returned None.")
                else:
                    processed_images.append(processed_img)
            except Exception as e:
                st.error(f"Image {i+1}: Error during {st.session_state.filter_option} - {e}")

        # Display side-by-side with download if images processed
        if processed_images:
            display_before_after(
                original_images[:len(processed_images)],
                processed_images,
                st.session_state.filter_option,
                st.session_state.filter_option.lower().replace(" ", "_")
            )