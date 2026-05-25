import google.generativeai as genai
from dotenv import load_dotenv
import os

# load environment variables
load_dotenv()
my_api_key = os.getenv("GEMINI_API_KEY")

# initialize the client if API key is present
if my_api_key:
    try:
        genai.configure(api_key=my_api_key)
    except Exception:
        # configuration failure will be handled in not_generator
        pass


def not_generator(images):
    """Generate a short note summary for a list of PIL images.

    This function attempts to call the configured Generative AI API. If the
    API key is missing or the API call fails, it returns a helpful message
    instead of raising an exception so the Streamlit UI can display it.
    """
    prompt = (
        "Summarize the pictures in note format in about 100 words. "
        "Use Markdown to differentiate sections where appropriate."
    )

    if not my_api_key:
        return "GEMINI_API_KEY is not set. Set it in your .env to enable AI summaries."

   
    try:

        response = genai.generate_text(model="gemini-3-flash-preview", prompt=prompt)
   
        if hasattr(response, "text"):
            return response.text
        return str(response)
    except Exception as e:
        return f"Error calling Generative AI API: {e}"
