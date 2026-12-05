import requests
from datetime import datetime, timezone, timedelta
from config import OPENWEATHER_API_KEY

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city: str) -> dict:
    """Get current weather for a city using OpenWeatherMap."""
    if not OPENWEATHER_API_KEY:
        return {"error": "OPENWEATHER_API_KEY is missing in .env"}

    params = {"q": city, "appid": OPENWEATHER_API_KEY, "units": "metric"}

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
    except requests.RequestException as e:
        return {"error": f"Network error: {e}"}

    if response.status_code == 401:
        return {"error": "Invalid or not-yet-activated API key (new keys can take up to 2 hours)."}
    if response.status_code == 404:
        return {"error": f"City '{city}' not found."}
    if response.status_code != 200:
        return {"error": f"API error {response.status_code}: {response.text}"}

    data = response.json()
    tz = timezone(timedelta(seconds=data["timezone"]))

    def fmt_time(ts):
        return datetime.fromtimestamp(ts, tz).strftime("%I:%M %p")

    return {
        "city": data["name"],
        "country": data["sys"]["country"],
        "description": data["weather"][0]["description"].title(),
        "temperature_c": data["main"]["temp"],
        "feels_like_c": data["main"]["feels_like"],
        "temp_min_c": data["main"]["temp_min"],
        "temp_max_c": data["main"]["temp_max"],
        "humidity_percent": data["main"]["humidity"],
        "pressure_hpa": data["main"]["pressure"],
        "wind_speed_ms": data["wind"]["speed"],
        "cloudiness_percent": data["clouds"]["all"],
        "visibility_m": data.get("visibility"),
        "sunrise": fmt_time(data["sys"]["sunrise"]),
        "sunset": fmt_time(data["sys"]["sunset"]),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(get_weather("Islamabad"), indent=2))