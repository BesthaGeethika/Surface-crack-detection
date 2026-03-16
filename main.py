import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# Mock login credentials
USERNAME = "user"
PASSWORD = "password"

# Initialize session state for login
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

# Fixed confidence threshold
CONFIDENCE_THRESHOLD = 0.5

# Function to display a custom header with a mixed pastel gradient background
def display_custom_header():
    st.markdown(
        """
        <style>
        .header-container {
            background: linear-gradient(135deg, #FFB6C1, #BFD3C1, #FFCCB6, #D3B6FF); /* Mixed pastel gradient */
            padding: 20px;
            border-radius: 15px;
            text-align: center;
            margin-bottom: 20px;
        }
        .header-text {
            font-size: 2.5em;
            color: #000000; /* Black text for contrast */
            font-weight: bold;
            margin: 0;
        }
        </style>
        <div class="header-container">
            <h1 class="header-text">Surface Crack Detection System</h1>
        </div>
        """,
        unsafe_allow_html=True
    )

# Function to load model based on user selection
def load_model(model_choice):
    model_paths = {
        "CNN": "C:\\Users\\geeth\\OneDrive\\Documents\\\\Desktop\\project5\\cnn_model.keras",
        "ResNet50": "C:\\Users\\geeth\\OneDrive\\Desktop\\project5\\resnet_model.keras",
        "Hybrid (CNN + VGG)": "C:\\Users\\geeth\\OneDrive\\Desktop\\project5\\hybrid_model.keras"
    }
    model = tf.keras.models.load_model(model_paths.get(model_choice))
    return model

# Function to preprocess the uploaded image
def preprocess_image(image):
    image = Image.open(image).resize((128, 128))
    image_array = np.expand_dims(np.array(image) / 255.0, axis=0)
    return image_array

# Function to predict image label
def predict_image(model, image):
    image_array = preprocess_image(image)
    prediction = model.predict(image_array)[0][0]
    result = "Crack" if prediction > CONFIDENCE_THRESHOLD else "No Crack"
    return result

# Login page design with a black header
def login():
    st.markdown(
        """
        <style>
        .login-container {
            padding: 50px;
            text-align: center;
        }
        .login-input {
            font-size: 1.2em;
            padding: 10px;
            width: 100%; /* Full width of the container */
            margin-top: 10px;
        }
        </style>
        <div class="login-container">
            <h2>🔑 Surface Crack Detection System Login</h2>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    username = st.text_input("Username", key="username", placeholder="Enter your username")
    password = st.text_input("Password", type="password", key="password", placeholder="Enter your password")
    
    if st.button("Login"):
        if username == USERNAME and password == PASSWORD:
            st.session_state['logged_in'] = True
            st.success("Logged in successfully!")
        else:
            st.error("Incorrect username or password.")

# Display information about each model
def display_model_info(model_choice):
    info_text = {
        "CNN": "A convolutional neural network model optimized for image classification.",
        "ResNet50": "A deeper Residual Network (ResNet50) designed for more complex image analysis.",
        "Hybrid (CNN + VGG)": "A custom hybrid model combining CNN and VGG for enhanced crack detection."
    }
    st.sidebar.markdown(f"*Model Description:* {info_text[model_choice]}")

# Display prediction report and allow download
def display_report(model_choice, result):
    report_text = f"""*Model:* {model_choice}\n*Prediction:* {result}"""
    st.write(report_text)
    st.download_button("📄 Download Report", report_text, file_name="prediction_report.txt")

# Main app logic
if not st.session_state['logged_in']:
    login()
else:
    display_custom_header()  # Display the new custom header with a pastel gradient background
    
    st.sidebar.title("🔍 Model Selection and Image Upload")
    model_choice = st.sidebar.selectbox("Select Model", ["CNN", "ResNet50", "Hybrid (CNN + VGG)"])
    display_model_info(model_choice)

    st.sidebar.subheader("Upload an Image")
    uploaded_image = st.file_uploader("Upload an image for crack detection", type=["jpg", "jpeg", "png"])

    if uploaded_image:
        # Display the uploaded image with a reduced size
        st.image(uploaded_image, caption="Uploaded Image", width=300)  # Reduced image width

        if st.button("🔍 Analyze Image"):
            with st.spinner("Processing..."):
                model = load_model(model_choice)
                
                if model:
                    result = predict_image(model, uploaded_image)
                    st.success("✅ Analysis Complete!")
                    st.write(f"*Prediction:* {result}")
                    
                    # Show and download report
                    display_report(model_choice, result)
                else:
                    st.error("❌ Model loading failed. Please check model path or file.")

    # Instructions section
    st.sidebar.markdown("---")
    st.sidebar.subheader("Instructions")
    st.sidebar.write(""" 
    1. *Select a model* from the dropdown menu.
    2. *Upload an image* of the surface you want to analyze.
    3. Click *Analyze Image* to receive the prediction.
    4. Download the *prediction report* for your records.
    """)

    # Footer
    st.sidebar.markdown("---")
    st.sidebar.markdown("Developed with ❤ by [our team](https://your-website.com)")













