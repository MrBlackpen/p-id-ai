# backend/app/graph/normalizer.py
import re

def normalize_id(value) -> str:
    """
    Accepts string OR dict from LLM output
    """
    if isinstance(value, dict):
        # try common keys
        value = (
            value.get("id")
            or value.get("name")
            or value.get("tag")
        )

    if not isinstance(value, str):
        return None

    return re.sub(r"\s+", "_", value.strip().upper())


def normalize_relationship(rel: dict):
    rtype = rel.get("type", "").upper()

    mapping = {
        "ALARM_TRIGGER": "TRIGGERS",
        "DISPLAY": "DISPLAYS",
        "SETPOINT_INPUT": "SETPOINT_INPUT",
        "MEASUREMENT": "MEASURES"
    }

    return mapping.get(rtype, rtype)


def normalize_gemini_output(raw: dict):
    nodes = {}
    edges = []

    # -------------------------------
    # 1️⃣ CREATE NODES FROM ENTITIES
    # -------------------------------
    for section in ["equipment", "valves", "pipes", "instruments"]:
        for name in raw.get(section, []):
            nid = normalize_id(name)
            if not nid:
                continue
            nodes[nid] = {
                "id": nid,
                "label": section.upper()
            }

    # -------------------------------
    # 2️⃣ CREATE EDGES FROM RELATIONSHIPS
    # -------------------------------
    relationships = raw.get("relationships", [])
    print("Normalized relationship count:", len(relationships))

    for rel in relationships:
        rtype = rel.get("type", "").upper()

        frm = (
            rel.get("from")
            or rel.get("source")
            or rel.get("instrument")
            or rel.get("equipment")
        )

        to = (
            rel.get("to")
            or rel.get("target")
            or rel.get("of")
            or rel.get("pipe")
            or rel.get("valve")
        )

        if not frm or not to:
            continue

        frm_id = normalize_id(frm)
        to_id = normalize_id(to)

        if not frm_id or not to_id:
            continue

        # ensure nodes exist
        nodes.setdefault(frm_id, {"id": frm_id})
        nodes.setdefault(to_id, {"id": to_id})

        edges.append({
            "from": frm_id,
            "to": to_id,
            "type": rtype,
            "properties": {
                k: v for k, v in rel.items()
                if k not in ["from", "to", "source", "target", "type"]
            }
        })

    return {
        "nodes": list(nodes.values()),
        "edges": edges
    }