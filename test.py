import requests

try:
    response = requests.get("https://api.openweathermap.org/data/2.5/weather", timeout=10)
    print("Status Code:", response.status_code)
except Exception as e:
    print("Error:", e)