# backend/app/llm/cypher.py
from app.llm.llm_client import call_llm

SYSTEM_PROMPT = """
You are a Neo4j Cypher expert for P&ID knowledge graphs.

Rules:
- Generate READ-ONLY Cypher
- Use MATCH, WHERE, RETURN only
- Node label is :Entity
- Node property is id
- Do NOT explain
- Do NOT use markdown
- Return ONLY Cypher
"""

def generate_cypher(question: str):
    prompt = f"""
Schema:
(:Entity {{id}})

User question:
{question}
"""
    return call_llm(SYSTEM_PROMPT, prompt).strip()
