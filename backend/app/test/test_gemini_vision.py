# backend/app/test/test_gemini_vision.py
from app.llm.vision import extract_pnid_kg

image_path = "uploads/d6a991abd1794140bb143ce6496c8abd/p-id_orig.jpg"

result = extract_pnid_kg(image_path)
print(result)
