# backend/app/pnid/graph.py
from fastapi import APIRouter, HTTPException
from app.graph.neo4j_manager import Neo4jManager
from app.config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD
from app.pnid.registry import get_pnid
from app.graph import query

router = APIRouter()

neo = Neo4jManager(
    uri=NEO4J_URI,
    user=NEO4J_USER,
    password=NEO4J_PASSWORD
)

@router.get("/{pnid_id}/graph")
def get_pnid_graph(pnid_id: str):
    record = get_pnid(pnid_id)

    if not record:
        raise HTTPException(status_code=404, detail="PNID not found")

    db_name = record["db_name"]

    query = """
    MATCH (n)
    OPTIONAL MATCH (n)-[r]->(m)
    RETURN n, type(r) AS rel_type, properties(r) AS rel_props, m
    """

    records = neo.run(query, database=db_name)

    nodes = {}
    edges = []

    for row in records:
        n = row.get("n")
        m = row.get("m")
        rel_type = row.get("rel_type")
        rel_props = row.get("rel_props") or {}

        # ---- nodes ----
        if isinstance(n, dict):
            nid = n.get("id")
            if nid:
                nodes[nid] = {"id": nid, "label": "Entity"}

        if isinstance(m, dict):
            mid = m.get("id")
            if mid:
                nodes[mid] = {"id": mid, "label": "Entity"}

        # ---- edges ----
        if n and m and rel_type:
            edges.append({
                "from": n["id"],
                "to": m["id"],
                "type": rel_type,
                "properties": rel_props
            })


    return {
        "nodes": list(nodes.values()),
        "edges": edges
    }
