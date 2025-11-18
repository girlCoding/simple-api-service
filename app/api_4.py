from fastapi import APIRouter

router = APIRouter()

@router.get("/info")
def get_info():
    return {"info": "This is API 4 providing static info"}
