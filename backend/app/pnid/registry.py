# backend/app/pnid/registry.py
import json
import os
from datetime import datetime

REGISTRY_PATH = "uploads/pnid_registry.json"


def _load_registry():
    if not os.path.exists(REGISTRY_PATH):
        return []
    with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_registry(data):
    os.makedirs(os.path.dirname(REGISTRY_PATH), exist_ok=True)
    with open(REGISTRY_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def add_pnid(pnid_id: str, filename: str, db_name: str):
    registry = _load_registry()

    registry.append({
        "pnid_id": pnid_id,
        "filename": filename,
        "db_name": db_name,
        "created_at": datetime.utcnow().isoformat()
    })

    _save_registry(registry)


def list_pnids():
    return _load_registry()


def get_pnid(pnid_id: str):
    for item in _load_registry():
        if item["pnid_id"] == pnid_id:
            return item
    return None


def delete_pnid(pnid_id: str):
    registry = _load_registry()
    new_registry = [p for p in registry if p["pnid_id"] != pnid_id]
    _save_registry(new_registry)
