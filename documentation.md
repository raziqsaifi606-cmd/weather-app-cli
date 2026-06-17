# Documentation - Weather App (CLI)

## 1. Objective

Build a simple, reliable command-line tool that gives users current
weather information for any city, demonstrating REST API integration
in Python.

## 2. How It Works (Logic Flow)

1. The user runs the script with a city name argument, e.g.
   `python3 weather_app.py London`.
2. If `--demo` is passed (or no real API key has been configured),
   `get_weather_demo()` looks up the city in a small offline
   dictionary of sample data.
3. Otherwise, `get_weather_live()` sends a GET request to the
   OpenWeatherMap `/weather` endpoint with the city name, API key,
   and `units=metric` so temperatures come back in Celsius.
4. The JSON response is parsed to pull out temperature, "feels like"
   temperature, weather condition, humidity, and wind speed.
5. `display_weather()` formats and prints this data as a clean,
   readable report in the terminal.
6. Specific error cases (invalid API key → HTTP 401, city not found →
   HTTP 404, network failures) are caught and shown as friendly
   messages instead of raw error tracebacks.

## 3. Key Design Decisions

- **Demo mode** was essential so the project can be evaluated and
  tested without requiring every reviewer to sign up for their own
  API key or have internet access during testing.
- **Automatic fallback to demo mode** when no API key has been
  configured means the app never crashes confusingly on first run —
  it explains what's happening and shows working sample output.
- **`units=metric` parameter**: requested directly from the API
  rather than converting from Kelvin manually, which keeps the code
  simpler and less error-prone.

## 4. Possible Future Improvements

- Add a 5-day forecast view using OpenWeatherMap's forecast endpoint
- Add support for displaying results in Fahrenheit (`--units imperial`)
- Cache recent lookups locally to reduce repeated API calls
- Add a `--json` flag to output machine-readable data for scripting

## 5. Testing Performed

The app was tested in `--demo` mode against multiple sample cities
(London, Delhi). Both produced correctly formatted weather reports
with all expected fields (condition, temperature, humidity, wind
speed). Error handling was verified by passing a city not present in
the demo dataset, which produced a clear, friendly error message
listing the available demo cities instead of crashing.
