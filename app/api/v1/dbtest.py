from fastapi import APIRouter, HTTPException
from app.core.database import test_db_connection

router = APIRouter(prefix="/health", tags=["Health"])

@router.get("")
def health():
    try:
        test_db_connection()
        return {"status": "ok", "database": "connected"}
    except Exception:
        raise HTTPException(status_code=500, detail="Database not connected")
