from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

API_KEY = os.getenv("WEATHER_API_KEY")
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    error = None
    city = None

    if request.method == "POST":
        city = request.form.get("city")
        try:
            response = requests.get(BASE_URL, params={
                "q": city,
                "appid": API_KEY,
                "units": "metric",
                "lang": "ua"
            })
            data = response.json()

            if response.status_code == 200:
                weather = {
                    "city": data["name"],
                    "country": data["sys"]["country"],
                    "temp": round(data["main"]["temp"]),
                    "feels_like": round(data["main"]["feels_like"]),
                    "humidity": data["main"]["humidity"],
                    "description": data["weather"][0]["description"],
                    "icon": data["weather"][0]["icon"],
                    "wind": round(data["wind"]["speed"]),
                    "pressure": data["main"]["pressure"],
                }
            else:
                error = "Місто не знайдено"
        except Exception as e:
            error = "Помилка з'єднання з API"

    return render_template("index.html", weather=weather, error=error, city=city)

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
