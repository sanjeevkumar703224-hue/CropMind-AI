from fastapi import FastAPI

from database.connection import engine, Base
from models import crop
from api import crop as crop_api


app = FastAPI(
    title="CropMind AI",
    description="Multimodal AI Framework for Precision Crop Advisory",
    version="1.0"
)


Base.metadata.create_all(bind=engine)


app.include_router(crop_api.router)


@app.get("/")
def home():
    return {
        "status": "success",
        "message": "CropMind AI Backend Running"
    }