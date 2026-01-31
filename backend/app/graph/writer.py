# backend/app/graph/writer.py
from fastapi import HTTPException
from app.graph.neo4j_manager import Neo4jManager
from app.config import (
    NEO4J_URI,
    NEO4J_USER,
    NEO4J_PASSWORD
)

neo = Neo4jManager(
    uri=NEO4J_URI,
    user=NEO4J_USER,
    password=NEO4J_PASSWORD
)

def create_pnid_graph(pnid_id: str, graph: dict):
    db_name = f"pnid-{pnid_id}"

    if not graph["nodes"]:
        raise HTTPException(
            status_code=422,
            detail="No valid PNID entities extracted"
        )

    neo.create_database(db_name)

    # Insert nodes
    for node in graph["nodes"]:
        neo.run(
            "MERGE (n:Entity {id: $id})",
            database=db_name,
            params={"id": node["id"]}
        )

    # Insert relationships
    for edge in graph["edges"]:
        neo.run(
            f"""
            MATCH (a:Entity {{id: $from}})
            MATCH (b:Entity {{id: $to}})
            MERGE (a)-[r:`{edge['type']}`]->(b)
            SET r += $props
            """,
            database=db_name,
            params={
                "from": edge["from"],
                "to": edge["to"],
                "props": edge.get("properties", {})
            }
        )

    return db_name
