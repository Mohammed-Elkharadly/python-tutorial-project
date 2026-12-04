import os
from pprint import pprint
from typing import Any

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")


def get_current_weather(city: str = "Cairo"):
    url = "https://api.weatherapi.com/v1/current.json"

    params: dict[str, Any] = {"key": API_KEY, "q": city}

    res = requests.get(url, params=params).json()

    return res


if __name__ == "__main__":
    print("*** Get current weather conditions ***")

    city_name = input("Please enter a city name:\n")

    weather_data = get_current_weather(city_name)

    pprint(weather_data)
