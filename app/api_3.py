from fastapi import APIRouter

router = APIRouter()

@router.get("/data")
def get_data():
    return {"data": [1, 2, 3, 4, 5]}
