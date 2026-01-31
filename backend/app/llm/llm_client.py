# backend/app/llm/llm_client.py
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

def call_llm(system, user):
    res = model.generate_content(
        [system, user],
        generation_config={"temperature": 0}
    )
    return res.text.strip()
