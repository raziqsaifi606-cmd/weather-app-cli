# Weather App (CLI)

**Intern ID:** CITS4010
**Intern Name:** Raziq Saifi
**Internship Duration:** 4 Weeks
**Project Name:** Weather App (CLI)
**Domain:** Python Programming

## Project Scope

A command-line application that retrieves and displays current
weather conditions for any city in the world. It connects to the free
**OpenWeatherMap API** to fetch live data including temperature,
"feels like" temperature, weather condition, humidity, and wind
speed. A built-in **demo mode** (`--demo`) provides sample offline
data for several major cities, so the app's functionality can be
fully tested and demonstrated without an internet connection or an
API key.

## Features

- Fetches live weather data for any city via OpenWeatherMap API
- Displays temperature (°C), "feels like" temperature, condition,
  humidity, and wind speed in a clean formatted report
- `--demo` mode with offline sample data (Delhi, Mumbai, London, New York)
- Clear, friendly error messages for invalid cities or API keys
- Automatically falls back to demo mode if no API key has been configured

## Tech Stack

- Python 3
- `requests` - for calling the OpenWeatherMap REST API
- OpenWeatherMap API (free tier) - https://openweathermap.org/api

## Folder Structure

```
04_Weather_App_CLI/
├── weather_app.py             # main script
├── README.md                  # this file
├── documentation.md           # detailed documentation
└── screenshots/
    └── weather_output.png     # sample run output
```

## How to Run

```bash
# Demo mode - no API key or internet required
python3 weather_app.py London --demo
python3 weather_app.py "New York" --demo

# Live mode - requires a free API key from openweathermap.org/api
python3 weather_app.py London --api-key YOUR_API_KEY_HERE
```

> To use live data permanently, paste your API key into the
> `DEFAULT_API_KEY` variable at the top of `weather_app.py`.

## Sample Output

See `screenshots/weather_output.png` for sample runs in demo mode.

## Deliverables Included

- [x] Source Code (`weather_app.py`)
- [x] README File
- [x] Screenshots / Output Images
- [x] Documentation (`documentation.md`)

## Author

**Raziq Saifi** | Intern ID: CITS4010 | Python Programming Internship
