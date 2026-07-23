import requests

API_KEY = "7a393d383d6b5a074086cf3cb93366a6"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

params = {
    "q": "Bangalore",
    "appid": API_KEY,
    "units": "metric"
}

response = requests.get(BASE_URL, params=params, timeout=10)

print("Status Code:", response.status_code)
print(response.json())