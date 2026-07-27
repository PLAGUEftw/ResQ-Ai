import requests
from config import Config

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    url = (
        f"{BASE_URL}"
        f"?q={city}"
        f"&appid={Config.OPENWEATHER_API_KEY}"
        f"&units=metric"
    )

    response = requests.get(url)
    data = response.json()

    rainfall = data.get("rain", {}).get("1h", 0)

    return {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "wind_speed": round(data["wind"]["speed"] * 3.6, 1),
        "rainfall": rainfall,
        "description": data["weather"][0]["description"],
    }