"""
Weather Notifier CLI
Fetches real-time weather and speaks the result using text-to-speech.
"""

import requests
import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def get_weather(city):
    API_KEY = "https://wttr.in"  # Free text-based weather API
    url = f"{API_KEY}/{city}?format=%C+%t+%w"

    try:
        response = requests.get(url)
        return response.text
    except:
        return "Error: Unable to fetch weather data"

if __name__ == "__main__":
    print("🌤️ Weather Notifier CLI")
    city = input("Enter city name: ").strip()

    weather = get_weather(city)

    print(f"\nWeather in {city}: {weather}")
    speak(f"The weather in {city} is {weather}")
