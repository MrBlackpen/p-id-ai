# backend/app/pnid/list.py
from fastapi import APIRouter
from app.pnid.registry import list_pnids

router = APIRouter()

@router.get("/list")
def get_pnid_list():
    return list_pnids()
