# backend/app/chat/chat_router.py
from fastapi import APIRouter, HTTPException
from app.pnid.registry import get_pnid
from app.graph.neo4j_manager import Neo4jManager
from app.config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD
from app.llm.cypher import generate_cypher
from app.llm.answer import generate_answer
from app.llm.cypher_guard import validate_cypher

router = APIRouter()

neo = Neo4jManager(
    uri=NEO4J_URI,
    user=NEO4J_USER,
    password=NEO4J_PASSWORD
)

@router.post("/{pnid_id}")
def chat_with_pnid(pnid_id: str, body: dict):
    question = body.get("question")
    if not question:
        raise HTTPException(400, "Question required")

    record = get_pnid(pnid_id)
    if not record:
        raise HTTPException(404, "PNID not found")

    # 1️⃣ LLM → Cypher
    cypher = generate_cypher(question)

    # 2️⃣ Safety check
    validate_cypher(cypher)

    # 3️⃣ Execute on PNID DB
    data = neo.run(cypher, database=record["db_name"])

    # 4️⃣ LLM → Answer
    answer = generate_answer(question, data)

    return {
        "question": question,
        "cypher": cypher,
        "data": data,
        "answer": answer
    }
