import os
import requests
from flask import Flask, render_template, request

app = Flask(__name__)

# REPLACE THIS WITH YOUR ACTUAL WEATHERSTACK API KEY
API_KEY = os.environ.get("API_KEY")
BASE_URL = "http://api.weatherstack.com/current"


@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None
    error_msg = None

    if request.method == "POST":
        city = request.form.get("city")
        if city:
            # Setup the API parameters
            params = {"access_key": API_KEY, "query": city}

            try:
                response = requests.get(BASE_URL, params=params)
                data = response.json()

                # Weatherstack returns a specific 'error' key if things go wrong
                if "error" in data:
                    error_msg = data["error"].get(
                        "info", "Could not retrieve weather data."
                    )
                else:
                    weather_data = data
            except requests.exceptions.RequestException:
                error_msg = (
                    "Failed to connect to the weather service. Please try again."
                )

    return render_template(
        "index.html", weather=weather_data, error=error_msg
    )


if __name__ == "__main__":
    app.run(debug=True)