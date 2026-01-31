# backend/app/pnid/process.py
from fastapi import APIRouter, HTTPException
from app.llm.vision import extract_pnid_kg
from app.graph.normalizer import normalize_gemini_output
from app.graph.writer import create_pnid_graph
import json
import os
from app.utils.pdf_utils import pdf_to_images
from app.utils.csv_utils import parse_csv_to_text
from app.llm.vision import extract_pnid_from_text
from app.graph.merge import merge_graphs
from app.pnid.registry import add_pnid


router = APIRouter()

@router.post("/{pnid_id}/process")
def process_pnid(pnid_id: str):
    upload_dir = f"uploads/{pnid_id}"
    files = os.listdir(upload_dir)

    if not files:
        raise HTTPException(status_code=404, detail="No files found for PNID")

    filename = files[0]
    file_path = os.path.join(upload_dir, filename)

    file_type = detect_file_type(filename)

    # ---------------- IMAGE ----------------
    if file_type == "image":
        raw = extract_pnid_kg(file_path)

        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError:
            raise HTTPException(502, "LLM failed to return valid JSON")

        graph = normalize_gemini_output(parsed)

    # ---------------- PDF ----------------
    elif file_type == "pdf":
        try:
            image_paths = pdf_to_images(file_path, upload_dir)
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail="PDF processing requires Poppler to be installed on server"
            )

        all_graphs = []
        for img_path in image_paths:
            raw = extract_pnid_kg(img_path)
            try:
                parsed = json.loads(raw)
            except json.JSONDecodeError:
                continue

            g = normalize_gemini_output(parsed)
            if g["nodes"]:
                all_graphs.append(g)

        if not all_graphs:
            raise HTTPException(503, "PDF processing failed")

        graph = merge_graphs(all_graphs)

    # ---------------- CSV ----------------
    elif file_type == "csv":
        text = parse_csv_to_text(file_path)
        raw = extract_pnid_from_text(text)

        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError:
            raise HTTPException(502, "LLM failed to return valid JSON")

        graph = normalize_gemini_output(parsed)

    else:
        raise HTTPException(415, "Unsupported file type")

    # ---------------- SAFETY ----------------
    print("Final graph node count:", len(graph["nodes"]))
    print("Final graph edge count:", len(graph["edges"]))

    if not graph["nodes"]:
        raise HTTPException(422, "No valid PNID entities extracted")

    db_name = create_pnid_graph(pnid_id, graph)
    add_pnid(
        pnid_id=pnid_id,
        filename=filename,
        db_name=db_name
    )

    return {
        "status": "processed",
        "database": db_name,
        "nodes": len(graph["nodes"]),
        "edges": len(graph["edges"])
    }


def detect_file_type(filename: str):
    ext = filename.lower().split(".")[-1]
    if ext in ["png", "jpg", "jpeg"]:
        return "image"
    if ext == "pdf":
        return "pdf"
    if ext == "csv":
        return "csv"
    raise ValueError("Unsupported file type")