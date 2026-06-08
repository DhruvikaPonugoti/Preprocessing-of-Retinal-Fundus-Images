
import streamlit as st
from io import BytesIO
import base64
import os
from PIL import Image

# Set page configuration
st.set_page_config(
    page_title="Image Preprocessing",
    layout="wide"
)


# Custom CSS 
st.markdown(
    """
    <style>
        .stApp {
        background-color: #000000;
    }
        .subtitle {
            font-size: 22px;
            text-align: center;
            color: #444;
            font-weight: 600;
            max-width: 800px;
            margin: 20px auto;
            padding-top: 10px;
            line-height: 1.5;
        }
        .feature-section {
            margin-top: 40px;
            display: flex;
            justify-content: center;
            gap: 20px;
            flex-wrap: wrap;
        }
        .feature-card {
            background-color: #ffffff;
            width: 85%;
            height: 220px; /* Slightly increased height for proper spacing */
            padding: 20px;
            border-radius: 10px;
            border: 1px solid #ddd;
            text-align: center;
            color: #333;
            font-size: 18px;
            font-weight: 600;
            box-shadow: 2px 2px 8px rgba(0, 0, 0, 0.1);
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            margin: 0 auto;
            position: relative;
        }
        .feature-icon {
            font-size: 40px;
            display: block;
            margin-bottom: 10px; /* Ensures consistent spacing */
        }
        .feature-title {
            margin: 5px 0;
            font-size: 20px;
            font-weight: bold;
        }
        .feature-description {
            font-size: 14px;
            color: #555;
            max-width: 90%;
        }
        .footer {
            margin-top: 60px;
            text-align: center;
            padding: 15px;
            border-top: 1px solid #ddd;
            color: #555;
            font-size: 14px;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# Include Font Awesome
st.markdown("""
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.2/css/all.min.css">
""", unsafe_allow_html=True)

# Display Banner Image
image_path = r"C:\Users\DHRUVIKA PONUGOTI\OneDrive\Desktop\eye banner1.jpg"

if os.path.exists(image_path):
    img = Image.open(image_path)
    
    # Convert image to base64
    buffered = BytesIO()
    img.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()

    # Display Image with Responsive Height Adjustment
    st.markdown(
        f"""
        <style>
            .banner-container {{
                width: 100%;
                display: flex;
                justify-content: center;
            }}
            .banner-container img {{
                width: 80%;  /* Keep width constant */
                height: 40vh; /* Adjust height based on viewport */
                max-height: 250px; /* Prevent it from getting too big */
                min-height: 120px; /* Prevent it from becoming too small */
                object-fit: cover;
                border-radius: 10px;
            }}
            
        </style>
        <div class="banner-container">
            <img src="data:image/png;base64,{img_str}" />
        </div>
        """,
        unsafe_allow_html=True
    )
else:
    st.error(f"Image not found at path: {image_path}")


# Title & Subtitle
st.markdown(
    """
    <div style="text-align: center; margin-top: 10px;">
        <p style="font-size: 18px; color: #FDFAF6;">
            <em>
                Preprocessing is a crucial step in preparing retinal images for deep learning models.
                Clean, well-enhanced images lead to better feature extraction, improved accuracy,
                and more reliable results in medical AI applications. This web app simplifies the
                preprocessing workflow, helping you build stronger, more effective models for retinal analysis.
            </em>
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# Features Section Title
st.markdown('<h2 style="text-align:center; margin-top:30px; border-bottom: 2px solid #ddd; padding-bottom: 10px;">Key Features</h2>', unsafe_allow_html=True)
st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)
# Create columns for features (Ensuring One-Line Layout)
col1, col2, col3, col4 = st.columns(4)

# Define features with Font Awesome icons
features = [
    ('<i class="fas fa-upload" style="color: #4CAF50;"></i>', "Upload Images", "Easily upload retinal images for preprocessing."),
    ('<i class="fas fa-sliders" style="color: #2196F3;"></i>', "Apply Filters", "Adjust brightness, apply CLAHE, and enhance images."),
    ('<i class="fas fa-eye" style="color: #FF9800;"></i>', "Segment Optic Disc", "Identify key structures for medical insights."),
    ('<i class="fas fa-download" style="color: #E91E63;"></i>', "Download Images", "Save your enhanced images instantly."),
]

# Render each feature with an enhanced design
for col, feature in zip([col1, col2, col3, col4], features):
    with col:
        st.markdown(f"""
            <div class="feature-card" style="
                background: rgba(255, 255, 255, 0.1); 
                backdrop-filter: blur(10px);
                -webkit-backdrop-filter: blur(10px);
                border: 1px solid rgba(255, 255, 255, 0.18);
                box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
                transition: all 0.3s ease;
                cursor: pointer;
                overflow: hidden;
                position: relative;
                border-radius: 16px;
                padding: 25px 15px;
                height: 250px;
            ">
                <div style="
                    font-size: 40px; 
                    margin-bottom: 20px;
                    background: linear-gradient(135deg, rgba(255, 255, 255, 0.1), rgba(255, 255, 255, 0.05));
                    width: 90px;
                    height: 90px;
                    border-radius: 50%;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
                    border: 1px solid rgba(255, 255, 255, 0.12);
                ">{feature[0]}</div>
                <h3 style="color: white; margin: 10px 0; font-size: 22px; font-weight: 600;">{feature[1]}</h3>
                <p style="font-size: 15px; color: rgba(255, 255, 255, 0.75); line-height: 1.5;">{feature[2]}</p>
                <div style="
                    position: absolute;
                    bottom: 0;
                    left: 0;
                    width: 100%;
                    height: 4px;
                    background: linear-gradient(90deg, #4CAF50, #2196F3, #FF9800, #E91E63);
                    background-size: 300% 100%;
                    animation: gradient-animation 3s ease infinite;
                "></div>
            </div>
        """, unsafe_allow_html=True)

# Add keyframes animation once, outside the loop
st.markdown("""
    <style>
        @keyframes gradient-animation {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }
        
        /* Add hover effect for the cards */
        .feature-card:hover {
            transform: translateY(-8px);
            box-shadow: 0 12px 40px 0 rgba(31, 38, 135, 0.5) !important;
        }
    </style>
""", unsafe_allow_html=True)

# Custom centered button with glassmorphism styling
# Replace the current button section with this improved version

# Create a properly centered "Get Started Now" button using Streamlit's columns
st.markdown("<div style='height: 40px;'></div>", unsafe_allow_html=True)  # Add spacing before button

# Create a centered button with proper styling
col1, col2, col3 = st.columns([3, 2, 3])
with col2:
    # Apply custom button styling
    st.markdown("""
        <style>
            .stButton > button {
                width: 100%;
                background: rgba(255, 255, 255, 0.15);
                color: white;
                border: 1px solid rgba(255, 255, 255, 0.3);
                border-radius: 30px;
                padding: 12px 20px;
                font-size: 18px;
                font-weight: 600;
                cursor: pointer;
                backdrop-filter: blur(10px);
                -webkit-backdrop-filter: blur(10px);
                box-shadow: 0 8px 32px rgba(31, 38, 135, 0.2);
                transition: all 0.3s ease;
            }
            .stButton > button:hover {
                background: rgba(255, 255, 255, 0.25);
                transform: translateY(-3px);
                box-shadow: 0 12px 20px rgba(31, 38, 135, 0.3);
            }
        </style>
    """, unsafe_allow_html=True)
    
    # Create the button with proper label
    if st.button("Get Started Now", key="start_button"):
        st.switch_page("pages/app.py")

st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)  # Add spacing after button

# Apply custom button styling with transparent hover effect
st.markdown("""
    <style>
        .stButton > button {
            width: 100%;
            background: rgba(255, 255, 255, 0.15);
            color: white;
            border: 1px solid rgba(255, 255, 255, 0.3);
            border-radius: 30px;
            padding: 12px 20px;
            font-size: 18px;
            font-weight: 600;
            cursor: pointer;
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            box-shadow: 0 8px 32px rgba(31, 38, 135, 0.2);
            transition: all 0.3s ease;
        }
        .stButton > button:hover {
            background: rgba(255, 255, 255, 0.05); /* More transparent on hover */
            transform: translateY(-3px);
            box-shadow: 0 12px 20px rgba(31, 38, 135, 0.3);
            border: 1px solid rgba(255, 255, 255, 0.5); /* More visible border on hover */
            color: #00ffcc !important; /* Bright red text on hover */
        }
    </style>
""", unsafe_allow_html=True)

# Quick FAQ
st.markdown('<h2 style="text-align:center; margin-top:50px; border-bottom: 2px solid #ddd; padding-bottom: 10px;">Frequently Asked Questions</h2>', unsafe_allow_html=True)
with st.expander("What image formats are supported?"):
    st.write("Our tool supports common image formats including JPG, PNG, and ZIP foler.")
with st.expander("Is my data secure?"):
    st.write("All uploaded images are processed locally and not stored, ensuring full privacy and security.")
with st.expander("Can I use this for research purposes?"):
    st.write("Yes! This tool is designed for both clinical and research applications.")

# Footer
st.markdown(
    """
    <div class="footer">
        © 2025 Retinal Image Preprocessing Tool | Designed for medical professionals and researchers
    </div>
    """,
    unsafe_allow_html=True
)