from fastapi import APIRouter
from services.crop_service import recommend_crop


router = APIRouter(
    prefix="/crop",
    tags=["Crop"]
)


@router.get("/")
def get_crop():
    return recommend_crop()