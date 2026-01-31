# backend/app/llm/vision.py
import json
import os
import base64
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

# Initialize Google Generative AI
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise RuntimeError("❌ GEMINI_API_KEY not found in environment")

genai.configure(api_key=GEMINI_API_KEY)
g_model = genai.GenerativeModel("gemini-2.5-flash")

SYSTEM_PROMPT = """
You are a senior instrumentation and process engineer.

Analyze the given P&ID (Piping and Instrumentation Diagram).

Extract and return ONLY valid JSON with the following keys:
- equipment
- valves
- pipes
- instruments
- relationships

Rules:
- Do not explain
- Do not use markdown
- Do not add extra text
- Use engineering-standard names
"""

def extract_pnid_kg(image_path: str, retries=2):
    for attempt in range(retries):
        try:
            with open(image_path, "rb") as f:
                image_bytes = f.read()

            response = g_model.generate_content([
                SYSTEM_PROMPT,
                {
                    "mime_type": "image/jpeg",
                    "data": base64.standard_b64encode(image_bytes).decode("utf-8")
                }
            ],
            generation_config={
                "temperature": 0.1
            })

            return response.text.strip()
        
        except Exception as e:
            print(f"Gemini attempt {attempt+1} failed:", e)
    
    return json.dumps({
        "error": "LLM_TIMEOUT",
        "equipment": [],
        "valves": [],
        "pipes": [],
        "instruments": [],
        "relationships": []
    })

def extract_pnid_from_text(text: str):
    response = g_model.generate_content(
        [
            SYSTEM_PROMPT,
            "The following is structured CSV content extracted from a P&ID system:",
            text
        ],
        generation_config={"temperature": 0.1}
    )
    return response.text.strip()
