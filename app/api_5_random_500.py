import random
from fastapi import APIRouter, HTTPException

router = APIRouter()

@router.get("/unstable")
def unstable_api():
    """
    30% chance of a 500 error for testing SRE monitoring.
    """
    if random.random() < 0.3:
        raise HTTPException(status_code=500, detail="Random 500 error occurred!")
    return {"message": "Success from unstable API"}
