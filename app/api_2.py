from fastapi import APIRouter

router = APIRouter()

@router.get("/status")
def get_status():
    return {"status": "running", "service": "API 2"}
