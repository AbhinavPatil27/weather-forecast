import requests
import pandas as pd

# ==========================
# OpenWeatherMap API Details
# ==========================

API_KEY = "7a393d383d6b5a074086cf3cb93366a6"   # Replace with your actual API key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


# ==========================
# Function to Fetch Weather
# ==========================

def get_weather(city):

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"   # Temperature in Celsius
    }

    response = requests.get(BASE_URL, params=params)

    # Convert JSON response into Python Dictionary
    data = response.json()

    return data


# ==========================
# Main Program
# ==========================

if __name__ == "__main__":

    city = input("Enter city name: ")

    weather = get_weather(city)

    # Check if the API request was successful
    if weather.get("cod") != 200:
        print("Error:", weather.get("message"))
    else:

        # Create Pandas DataFrame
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

        # Display DataFrame
        print("\nWeather Data\n")
        print(weather_df)

        # Save DataFrame as CSV
        weather_df.to_csv("data/weather_data.csv", index=False)

        print("\nWeather data saved successfully!")