from sqlalchemy import Column, Integer, String
from database.connection import Base


class Crop(Base):

    __tablename__ = "crops"

    id = Column(Integer, primary_key=True, index=True)

    crop_name = Column(
        String,
        index=True
    )

    soil_type = Column(
        String
    )

    season = Column(
        String
    )

    recommendation = Column(
        String
    )