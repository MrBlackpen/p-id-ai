# backend/app/test/test_neo4j_create.py
from app.graph.writer import create_pnid_graph

pnid_id = "test123"

graph = {
    "nodes": [
        {"id": "FS_05"},
        {"id": "FAL_05"}
    ],
    "edges": [
        {
            "from": "FS_05",
            "to": "FAL_05",
            "type": "TRIGGERS",
            "properties": {"condition": "Low Flow"}
        }
    ]
}

db_name = create_pnid_graph(pnid_id, graph)
print("Created database:", db_name)
