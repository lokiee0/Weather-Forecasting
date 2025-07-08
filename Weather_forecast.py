import requests
import json
import os

def get_weather(city_name, api_key, units="metric"):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units={units}"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        # Convert temperature symbol based on units
        temp_unit = "°C" if units == "metric" else "°F"

        weather = {
            "City": data["name"],
            "Temperature": f"{data['main']['temp']}{temp_unit}",
            "Humidity": f"{data['main']['humidity']}%",
            "Weather": data["weather"][0]["description"].capitalize(),
            "Wind Speed": f"{data['wind']['speed']} m/s"
        }

        return weather

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error: {http_err}")
    except requests.exceptions.RequestException as err:
        print(f"Network error: {err}")
    except KeyError:
        print("Error: Check the city name or API key.")
    return None

def display_weather(weather_data):
    print("\n📍 Weather Report:")
    for key, value in weather_data.items():
        print(f"{key}: {value}")

def save_to_history(weather_data, filename="weather_history.txt"):
    try:
        with open(filename, "a") as file:
            file.write(json.dumps(weather_data) + "\n")
        print("✅ Weather data saved to history.")
    except IOError:
        print("⚠️ Could not save history.")

def choose_units():
    choice = input("Choose temperature unit - (C)elsius or (F)ahrenheit: ").strip().lower()
    return "imperial" if choice == "f" else "metric"

def main():
    print("🌤️ Welcome to the Enhanced Weather App!")
    api_key = "your_api_key_here"  # Replace with your actual API key

    if not api_key or api_key == "your_api_key_here":
        print("⚠️ Please enter your valid OpenWeatherMap API key in the code.")
        return

    city = input("Enter city name: ").strip()
    if not city:
        print("❌ City name cannot be empty.")
        return

    units = choose_units()
    weather_data = get_weather(city, api_key, units)

    if weather_data:
        display_weather(weather_data)
        save_to_history(weather_data)
    else:
        print("❌ Failed to retrieve weather data.")

if __name__ == "__main__":
    main()