# backend/app/utils/pdf_utils.py
from pdf2image import convert_from_path
import os
from dotenv import load_dotenv

load_dotenv()
POPPLER_PATH = os.getenv("POPPLER_PATH")

def pdf_to_images(pdf_path: str, output_dir: str):
    images = convert_from_path(pdf_path, dpi=300,poppler_path=POPPLER_PATH)

    image_paths = []
    for i, img in enumerate(images):
        path = os.path.join(output_dir, f"page_{i+1}.png")
        img.save(path, "PNG")
        image_paths.append(path)

    return image_paths
