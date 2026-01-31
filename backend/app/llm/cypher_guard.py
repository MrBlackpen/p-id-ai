# backend/app/llm/cypher_guard.py
FORBIDDEN = [
    "CREATE", "MERGE", "DELETE", "SET", "DROP",
    "CALL", "LOAD", "APOC", "REMOVE"
]

def validate_cypher(cypher: str):
    upper = cypher.upper()
    for word in FORBIDDEN:
        if word in upper:
            raise ValueError(f"Forbidden Cypher keyword: {word}")
