# backend/app/pnid/delete.py
from fastapi import APIRouter, HTTPException
import shutil
import os

from app.graph.neo4j_manager import Neo4jManager
from app.config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD
from app.pnid.registry import get_pnid, delete_pnid

router = APIRouter()

neo = Neo4jManager(
    uri=NEO4J_URI,
    user=NEO4J_USER,
    password=NEO4J_PASSWORD
)

@router.delete("/{pnid_id}")
def delete_pnid_api(pnid_id: str):
    record = get_pnid(pnid_id)

    if not record:
        raise HTTPException(status_code=404, detail="PNID not found")

    # 1️⃣ Drop Neo4j database
    neo.drop_database(record["db_name"])

    # 2️⃣ Delete uploaded files
    upload_dir = f"uploads/{pnid_id}"
    if os.path.exists(upload_dir):
        shutil.rmtree(upload_dir)

    # 3️⃣ Remove from registry
    delete_pnid(pnid_id)

    return {"status": "deleted", "pnid_id": pnid_id}
