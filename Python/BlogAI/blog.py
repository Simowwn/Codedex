import os
from dotenv import load_dotenv
import google.generativeai as genai  # ✅ this is the missing import

# Load the .env file
load_dotenv()

# Configure Gemini API key
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def generate_blog(paragraph_topic):
    model = genai.GenerativeModel("gemini-2.0-flash-lite")
    prompt = f"Write a short paragraph about the following topic: {paragraph_topic}"
    response = model.generate_content(prompt)
    
    # Optional: print the full raw response for debugging
    if response and response.candidates:
        text = response.candidates[0].content.parts[0].text.strip()
        return text
    else:
        return "No response received."
    
    return response.text  # Return only the text portion
print(generate_blog("Who is Spiderman?"))
