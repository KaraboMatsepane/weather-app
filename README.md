# PyQt5 Weather App

This is a simple **Weather Application** built using **Python** and **PyQt5**. It allows users to enter a city name and retrieve real-time weather information using the **OpenWeatherMap API**.

## Features
- User-friendly GUI built with PyQt5.
- Displays temperature, weather description, and an emoji representing current conditions.
- Supports real-time weather data for any city.

## Requirements
- Python 3.x
- PyQt5
- requests

You can install dependencies by running:
```bash
pip install PyQt5 requests
```

## Setup Instructions
1. Create an account on [OpenWeatherMap](https://openweathermap.org/) and get your free API key.
2. Replace the placeholder API key in the code with your own key.
   ```python
   api_key = "YOUR_API_KEY_HERE"
   ```
3. Run the app:
   ```bash
   python weather_app.py
   ```

## Notes
- If emojis don’t appear in color, make sure your system has the **Segoe UI Emoji** font (on Windows) or an equivalent emoji-supporting font (on Linux/macOS).
- The weather icons are chosen based on the weather condition IDs provided by the OpenWeatherMap API.

## Example Output
```
City: Johannesburg
Temperature: 24°C
Condition: Partly Cloudy 🌤️
```

## License
This project is for educational and personal use.
