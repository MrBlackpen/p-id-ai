# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.pnid.upload import router as upload_router
from app.pnid.process import router as process_router
from app.pnid.list import router as list_router
from app.pnid.delete import router as delete_router
from app.pnid.graph import router as graph_router
from app.chat.chat_router import router as chat_router
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="PNID AI System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router, prefix="/pnid")
app.include_router(process_router, prefix="/pnid")
app.include_router(list_router, prefix="/pnid")
app.include_router(delete_router, prefix="/pnid")
app.include_router(graph_router, prefix="/pnid")
app.include_router(chat_router, prefix="/chat")
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

@app.get("/")
def root():
    return {"status": "PNID AI Backend Running"}
