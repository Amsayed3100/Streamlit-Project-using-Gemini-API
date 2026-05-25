import StreamlitProject.streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
from PIL import Image
import os

# Load environment variables
load_dotenv()

my_api_key = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=my_api_key)

# Load Model
model = genai.GenerativeModel("gemini-2.5-flash")

# File uploader
images = st.file_uploader(
    "Upload the photo of your notes",
    type=['jpg', 'jpeg', 'png'],
    accept_multiple_files=True
)



if images:
    
    pil_images = []

    for image in images:
        pil_images.append(Image.open(image))

    prompt = """
    Summarize the pictures in note format within 250 words.
    Make sure to add necessary markdown to differentiate sections.
    """

    response = model.generate_content(
        [prompt] + pil_images
    )

    st.markdown(response.text)