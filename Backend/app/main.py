from app.api.endpoints.images import router as images_router
from fastapi import FastAPI


app = FastAPI(
    title="Toon-Me API",
    version="1.0.0"
)

app.include_router(images_router)
