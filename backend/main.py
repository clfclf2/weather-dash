from fastapi import FastAPI
from weather_service import get_coordinates, get_weather

app = FastAPI()


@app.get("/")
def home():
    return {"message": "WeatherDash API running"}


@app.get("/weather")
def weather(city: str):

    location = get_coordinates(city)

    if location is None:
        return {"error": "City not found"}

    weather_data = get_weather(
        location["latitude"],
        location["longitude"]
    )

    current = weather_data["current_weather"]

    return {
        "city": location["name"],
        "temperature": current["temperature"],
        "wind_speed": current["windspeed"],
        "weather_code": current["weathercode"]
    }