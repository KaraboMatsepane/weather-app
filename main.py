import sys
import requests
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel,
    QLineEdit, QPushButton, QVBoxLayout
)
from PyQt5.Qt import Qt


class WeatherApp(QWidget):
    """
    A simple weather application built with PyQt5.

    Users can enter a city name to fetch real-time weather data
    from the OpenWeatherMap API. The app displays:
        - Temperature (in Celsius)
        - Weather description
        - Emoji representing current conditions

    This project demonstrates:
        - Widget creation and layout management
        - Event handling (button clicks)
        - API integration using the `requests` library
        - Graceful error handling and user feedback
    """

    def __init__(self):
        """
        Initializes the main window and creates UI elements.
        """
        super().__init__()

        # Create main widgets
        self.city_label = QLabel("Enter City name: ", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get weather", self)
        self.temperature_label = QLabel(self)
        self.emoji_label = QLabel(self)
        self.description_label = QLabel(self)

        # Initialize interface layout and styling
        self.initUI()

    def initUI(self):
        """
        Configures layout, alignment, styles, and connects button actions.
        """
        self.setWindowTitle("Weather App")
        self.setFixedSize(600, 600)  # Fixed window size for consistent layout

        # Stack widgets vertically
        vbox = QVBoxLayout()
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)
        self.setLayout(vbox)

        # Center-align text for all major widgets
        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        # Assign object names (used in stylesheet)
        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        # Apply basic styling (font, size, color)
        self.setStyleSheet("""
            QLabel, QPushButton {
                font-family: Calibri;
            }
            QLabel#city_label {
                font-size: 40px;
                font-style: italic;
            }
            QLineEdit#city_input {
                font-size: 40px;
            }
            QPushButton#get_weather_button {
                font-size: 30px;
                font-weight: bold;
            }
            QLabel#temperature_label {
                font-size: 75px;
            }
            QLabel#emoji_label {
                font-size: 100px;
                font-family: "Segoe UI Emoji";
            }
            QLabel#description_label {
                font-size: 50px;
            }
        """)

        # Connect button click to fetch weather data (no parentheses)
        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        """
        Fetches weather data from the OpenWeatherMap API based on user input.
        Handles HTTP and network errors.
        """
        api_key = "a445b0ef73205b10099849d00d153aa4"
        city = self.city_input.text().strip()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200:
                self.display_weather(data)

        except requests.exceptions.HTTPError as http_error:
            # Handle known HTTP status codes
            match response.status_code:
                case 400:
                    self.display_error("Bad request:\nPlease check your input.")
                case 401:
                    self.display_error("Unauthorized:\nInvalid API key.")
                case 403:
                    self.display_error("Forbidden:\nAccess is denied.")
                case 404:
                    self.display_error("Not found:\nCity not found.")
                case 500:
                    self.display_error("Internal server error:\nPlease try again later.")
                case 502:
                    self.display_error("Bad gateway:\nInvalid server response.")
                case 503:
                    self.display_error("Service unavailable:\nServer is down.")
                case 504:
                    self.display_error("Gateway timeout:\nNo server response.")
                case _:
                    self.display_error(f"HTTP error occurred:\n{http_error}")

        except requests.exceptions.ConnectionError:
            self.display_error("Connection error:\nPlease check your internet connection.")
        except requests.exceptions.Timeout:
            self.display_error("Timeout error:\nThe request took too long.")
        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many redirects:\nCheck the URL.")
        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Request error:\n{req_error}")

    def display_error(self, message: str):
        """
        Displays an error message on the main label and clears weather info.
        """
        self.temperature_label.setStyleSheet("font-size: 30px;")
        self.temperature_label.setText(message)
        self.emoji_label.clear()
        self.description_label.clear()

    def display_weather(self, data: dict):
        """
        Extracts and displays temperature, weather description, and emoji.
        """
        self.temperature_label.setStyleSheet("font-size: 75px;")

        # Convert from Kelvin to Celsius/Fahrenheit
        temperature_k = data["main"]["temp"]
        temperature_c = temperature_k - 273.15

        weather_id = data["weather"][0]["id"]
        weather_description = data["weather"][0]["description"]

        # Update UI
        self.temperature_label.setText(f"{temperature_c:.0f}℃")
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        self.description_label.setText(weather_description.capitalize())

    @staticmethod
    def get_weather_emoji(weather_id: int) -> str:
        """
        Maps OpenWeatherMap weather condition codes to emojis.
        Reference: https://openweathermap.org/weather-conditions
        """
        # Thunderstorm
        if 200 <= weather_id <= 232:
            return "⛈️"
        # Drizzle
        elif 300 <= weather_id <= 321:
            return "🌦️"
        # Rain
        elif 500 <= weather_id <= 504:
            return "🌧️"
        elif weather_id == 511:
            return "🌨️"
        elif 520 <= weather_id <= 531:
            return "🌦️"
        # Snow
        elif 600 <= weather_id <= 602:
            return "❄️"
        elif 611 <= weather_id <= 622:
            return "🌨️"
        # Atmosphere (fog, mist, etc.)
        elif 701 <= weather_id <= 711:
            return "🌫️"
        elif 721 <= weather_id <= 741:
            return "🌁"
        elif weather_id == 751:
            return "🏜️"
        elif weather_id == 761:
            return "🌪️"
        elif weather_id == 762:
            return "🌋"
        elif weather_id == 771:
            return "💨"
        elif weather_id == 781:
            return "🌪️"
        # Clear sky
        elif weather_id == 800:
            return "☀️"
        # Cloudy conditions
        elif weather_id == 801:
            return "🌤️"
        elif weather_id == 802:
            return "⛅"
        elif weather_id == 803:
            return "🌥️"
        elif weather_id == 804:
            return "☁️"
        # Unknown condition
        else:
            return "❔"


if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())