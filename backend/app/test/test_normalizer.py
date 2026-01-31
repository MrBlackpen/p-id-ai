# backend/app/test/test_normalizer.py
from app.graph.normalizer import normalize_gemini_output

sample = {
    "relationships": [
        {
            "type": "alarm_trigger",
            "from": "FS 05",
            "to": "FAL 05",
            "condition": "Low Flow"
        }
    ]
}

result = normalize_gemini_output(sample)
print(result)
