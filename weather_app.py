"""
=====================================================================
 PROJECT       : Weather App (CLI)
 INTERN ID     : CITS4010
 INTERN NAME   : Raziq Saifi
 DURATION      : 4 Weeks
 DESCRIPTION   : A command-line weather application that fetches the
                 current weather for any city using the OpenWeatherMap
                 API and displays temperature, condition, humidity
                 and wind speed.

                 A DEMO MODE (--demo) is included that uses sample
                 offline data, so the app can be tested even without
                 an internet connection or an API key.
=====================================================================
"""

import argparse
import requests

# ---------------------------------------------------------------
# Get your own free API key at: https://openweathermap.org/api
# Then either:
#   1) paste it below, or
#   2) pass it with --api-key YOUR_KEY when running the script
# ---------------------------------------------------------------
DEFAULT_API_KEY = "YOUR_OPENWEATHERMAP_API_KEY_HERE"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# Sample offline data used by --demo mode (no internet/API key required)
DEMO_DATA = {
    "delhi":   {"temp": 34.0, "feels_like": 37.0, "condition": "Haze",      "humidity": 45, "wind": 3.1},
    "mumbai":  {"temp": 29.0, "feels_like": 33.0, "condition": "Clouds",    "humidity": 78, "wind": 4.5},
    "london":  {"temp": 17.0, "feels_like": 16.0, "condition": "Light Rain","humidity": 80, "wind": 5.2},
    "new york":{"temp": 22.0, "feels_like": 23.0, "condition": "Clear",     "humidity": 55, "wind": 2.8},
}


def get_weather_live(city, api_key):
    """Fetch real-time weather data from the OpenWeatherMap API."""
    params = {"q": city, "appid": api_key, "units": "metric"}
    response = requests.get(BASE_URL, params=params, timeout=10)

    if response.status_code == 401:
        raise ValueError("Invalid API key. Get a free key at openweathermap.org/api")
    if response.status_code == 404:
        raise ValueError(f"City '{city}' not found. Check the spelling and try again.")
    response.raise_for_status()

    data = response.json()
    return {
        "temp": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "condition": data["weather"][0]["main"],
        "humidity": data["main"]["humidity"],
        "wind": data["wind"]["speed"],
    }


def get_weather_demo(city):
    """Return sample weather data for demo/offline mode."""
    key = city.lower().strip()
    if key not in DEMO_DATA:
        raise ValueError(
            f"No demo data for '{city}'. Available demo cities: "
            f"{', '.join(c.title() for c in DEMO_DATA)}"
        )
    return DEMO_DATA[key]


def display_weather(city, info):
    print("=" * 40)
    print(f" Weather Report for {city.title()}")
    print("=" * 40)
    print(f" Condition   : {info['condition']}")
    print(f" Temperature : {info['temp']} °C  (feels like {info['feels_like']} °C)")
    print(f" Humidity    : {info['humidity']}%")
    print(f" Wind Speed  : {info['wind']} m/s")
    print("=" * 40)


def main():
    parser = argparse.ArgumentParser(description="CLI Weather App")
    parser.add_argument("city", help="Name of the city, e.g. 'London'")
    parser.add_argument("--api-key", default=DEFAULT_API_KEY, help="Your OpenWeatherMap API key")
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Use offline demo data instead of calling the live API "
             "(no internet/API key needed). Try: Delhi, Mumbai, London, 'New York'."
    )
    args = parser.parse_args()

    try:
        if args.demo:
            info = get_weather_demo(args.city)
        else:
            if args.api_key == DEFAULT_API_KEY:
                print("No API key set - falling back to --demo mode.\n"
                      "(Add your free key from openweathermap.org/api to use live data.)\n")
                info = get_weather_demo(args.city)
            else:
                info = get_weather_live(args.city, args.api_key)

        display_weather(args.city, info)

    except ValueError as e:
        print(f"Error: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")


if __name__ == "__main__":
    main()
