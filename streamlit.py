import StreamlitProject.streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
from PIL import Image
import os

# Page setup
st.set_page_config(
    page_title="Note Summary and Quiz Generator",
    layout="wide"
)

# Load API key
load_dotenv()
my_api_key = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=my_api_key)
model = genai.GenerativeModel("gemini-2.5-flash")

# Sidebar
with st.sidebar:
    st.header("Controls")

    images = st.file_uploader(
        "Upload the photo of your notes",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True
    )

    difficulty = st.selectbox(
        "Enter the difficulty level of the quiz",
        ["Easy", "Medium", "Hard"]
    )

    generate_btn = st.button("Click the button to initiate AI")

# Main UI
st.title("Note Summary and Quiz Generator")
st.write("Upload up to three images to generate a note summary and quiz.")
st.divider()

pil_images = []

if images:
    st.subheader("Uploaded Images")

    cols = st.columns(3)

    for i, img in enumerate(images[:3]):
        image = Image.open(img)
        pil_images.append(image)

        with cols[i]:
            st.image(image, width=220)

if generate_btn:
    if not pil_images:
        st.warning("Please upload at least one image first.")
    else:
        with st.spinner("AI is generating notes..."):
            prompt = f"""
            Read the uploaded note images carefully.

            Generate the output in this format:

            ## Note Summary
            Summarize the pictures in note format within 250 words.
            Make sure to add necessary markdown to differentiate sections.
           
            """

            response = model.generate_content([prompt] + pil_images)

            st.subheader("Generated Note")
            st.markdown(response.text)
     












