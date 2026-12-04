from flask import Flask, render_template, request
from waitress import serve

from customError import *
from weather import get_current_weather

app = Flask(__name__)


@app.route("/")
@app.route("/index")
def index():
    return render_template("index.html")


@app.route("/weather")
def get_weather():
    try:
        city = "".join(request.args.get("city", "").split())

        if not bool(city):
            raise CustomError("Not Found, must provide a city name.", 400)
        elif len(city) < 2:
            raise CustomError("City name is too short", 400)

        weather_data = get_current_weather(city.strip())

        return render_template(
            "weather.html",
            title=weather_data["location"]["name"],
            status=weather_data["current"]["condition"]["text"],
            temp=weather_data["current"]["temp_c"],
            feels_like=weather_data["current"]["feelslike_c"],
        )

    except CustomError as error:
        return f"An error accurred: {error}", 500


if __name__ == "__main__":
    serve(app, host="0.0.0.0", port=3000)
