# backend/app/graph/merge.py
def merge_graphs(graphs: list):
    nodes = {}
    edges = []

    for g in graphs:
        for n in g["nodes"]:
            nodes[n["id"]] = n
        edges.extend(g["edges"])

    return {
        "nodes": list(nodes.values()),
        "edges": edges
    }
