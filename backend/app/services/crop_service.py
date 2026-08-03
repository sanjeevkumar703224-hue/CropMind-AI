def recommend_crop(data):

    if (
        data.temperature >= 25
        and data.humidity >= 70
        and data.rainfall >= 150
    ):
        crop = "Rice"
        soil = "Loamy"

    elif data.temperature >= 18:
        crop = "Wheat"
        soil = "Clay"

    else:
        crop = "Maize"
        soil = "Sandy"

    return {
        "recommended_crop": crop,
        "recommended_soil": soil,
        "temperature": data.temperature,
        "humidity": data.humidity,
        "ph": data.ph,
        "rainfall": data.rainfall
    }