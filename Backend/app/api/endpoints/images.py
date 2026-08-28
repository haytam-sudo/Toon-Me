from fastapi import APIRouter, UploadFile, File
from fastapi.responses import Response

from app.processors.cartoon_processor import CartoonProcessor


router = APIRouter(
    prefix="/api/v1/images",
    tags=["Images"]
)

processor = CartoonProcessor()


@router.post("/cartoonify")
async def cartoonify(file: UploadFile = File(...)):

    image_data = await file.read()

    processed_image = processor.process(image_data)

    return Response(
        content=processed_image,
        media_type="image/jpeg"
    )
