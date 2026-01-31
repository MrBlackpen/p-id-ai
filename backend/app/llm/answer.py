# backend/app/llm/answer.py
from app.llm.llm_client import call_llm

SYSTEM_PROMPT = """
You are an instrumentation engineer.

Given Neo4j query results, answer clearly and concisely.
Do not invent information.
"""

def generate_answer(question: str, data: list):
    prompt = f"""
Question:
{question}

Neo4j Result:
{data}
"""
    return call_llm(SYSTEM_PROMPT, prompt)
