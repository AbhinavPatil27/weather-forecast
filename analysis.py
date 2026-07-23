import requests
import pandas as pd
import os

# =====================================
# OpenWeatherMap API Configuration
# =====================================

API_KEY = "YOUR_API_KEY"   # Replace with your actual API key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# =====================================
# Function to Fetch Weather Data
# =====================================

def get_weather(city):
    """
    Fetch current weather data for a given city.
    Returns JSON response as a Python dictionary.
    """

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(BASE_URL, params=params)

    return response.json()


# =====================================
# Main Program
# =====================================

if __name__ == "__main__":

    city = input("Enter city name: ").strip()

    weather = get_weather(city)

    # Check if API returned an error
    if weather.get("cod") != 200:
        print("\nError:", weather.get("message"))

    else:

        weather_df = pd.DataFrame({
            "City": [weather["name"]],
            "Temperature (°C)": [weather["main"]["temp"]],
            "Feels Like (°C)": [weather["main"]["feels_like"]],
            "Humidity (%)": [weather["main"]["humidity"]],
            "Pressure (hPa)": [weather["main"]["pressure"]],
            "Wind Speed (m/s)": [weather["wind"]["speed"]],
            "Weather": [weather["weather"][0]["main"]],
            "Description": [weather["weather"][0]["description"]]
        })

        print("\n========== Weather Data ==========\n")
        print(weather_df)

        csv_file = "data/weather_data.csv"

        # Append if file exists, otherwise create it
        if os.path.exists(csv_file):
            weather_df.to_csv(
                csv_file,
                mode="a",
                header=False,
                index=False
            )
        else:
            weather_df.to_csv(
                csv_file,
                index=False
            )

        print("\nWeather data saved successfully!")