from fastapi import APIRouter

from schemas.crop_schema import CropInput
from services.crop_service import recommend_crop

router = APIRouter(
    prefix="/crop",
    tags=["Crop"]
)


@router.post("/recommend")
def crop_recommendation(data: CropInput):
    return recommend_crop(data)
