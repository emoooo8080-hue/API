import json
import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 41.31,
    "longitude": 69.28,
    "current_weather": True,
    "wind_speed_unit": "ms", 
}

try:
    response = requests.get(url, params=params, timeout=10)
except requests.RequestException as e:
    print("Ошибка сети:", e)
else:
    if response.status_code == 200:
        data = response.json()
        temp = data["current_weather"]["temperature"]
        wind = data["current_weather"]["windspeed"]
        print(f"Сейчас в Ташкенте: {temp:+.0f}°C, ветер {wind} м/с")


        with open("weather.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    else:
        print("Ошибка сервера:", response.status_code)