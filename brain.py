import os
import google.generativeai as genai
from dotenv import load_dotenv
import PIL.Image
import memory  # <--- NEW: Import Memory

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

model = genai.GenerativeModel('gemini-2.5-flash')
chat = model.start_chat(history=[])

def think(text):
    # 1. Get the Memory Context
    mem_context = memory.get_memory_string()
    
    # 2. Combine Memory + User Question
    full_prompt = f"{mem_context}\nUser says: {text}"
    
    # 3. Ask Gemini
    try:
        response = chat.send_message(full_prompt)
        return response.text
    except:
        return "My brain is having trouble connecting to Google."

def look_and_think(text_prompt, image_path):
    try:
        print("Brain: Analyzing image...")
        img = PIL.Image.open(image_path)
        response = model.generate_content([text_prompt, img])
        return response.text
    except Exception as e:
        return f"I had trouble seeing that. Error: {e}"