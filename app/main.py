from fastapi import FastAPI
from .api_1 import router as api1
from .api_2 import router as api2
from .api_3 import router as api3
from .api_4 import router as api4
from .api_5_random_500 import router as api5

app = FastAPI(
    title="Simple API Service",
    description="A Dockerized web service with 5 APIs, including a random 500 generator.",
    version="1.0.0"
)

app.include_router(api1, prefix="/api")
app.include_router(api2, prefix="/api")
app.include_router(api3, prefix="/api")
app.include_router(api4, prefix="/api")
app.include_router(api5, prefix="/api")
