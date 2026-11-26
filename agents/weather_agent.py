
import requests


# Coordinates of popular Kerala destinations
DESTINATIONS = {
    "munnar": (10.0889, 77.0595),
    "kochi": (9.9312, 76.2673),
    "wayanad": (11.6854, 76.1320),
    "alleppey": (9.4981, 76.3388),
    "alappuzha": (9.4981, 76.3388),
    "thekkady": (9.6031, 77.1610),
    "kovalam": (8.4004, 76.9787),
    "varkala": (8.7379, 76.7163),
    "kozhikode": (11.2588, 75.7804),
    "calicut": (11.2588, 75.7804),
    "kannur": (11.8745, 75.3704),
    "thalaserry": (11.7491, 75.4890),
    "thalassery": (11.7491, 75.4890),
    "kumarakom": (9.6175, 76.4300),
    "vagamon": (9.6850, 76.9000),
    "kasaragod": (12.4996, 74.9869),
    "kerala": (10.8505, 76.2711)
}


def weather_agent(destination):

    destination = destination.lower().strip()

    if destination not in DESTINATIONS:

        return (
            f"Sorry, I don't have coordinates for {destination}. "
            "Please try a supported Kerala destination."
        )

    latitude, longitude = DESTINATIONS[destination]

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "precipitation,"
            "weather_code,"
            "wind_speed_10m"
        ),
        "timezone": "Asia/Kolkata"
    }

    try:

        response = requests.get(
            url,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        current = data["current"]

        weather_report = f"""
CURRENT WEATHER REPORT

Destination: {destination.title()}
Observation Time: {current['time']}

Temperature: {current['temperature_2m']} °C
Humidity: {current['relative_humidity_2m']} %
Precipitation: {current['precipitation']} mm
Weather Code: {current['weather_code']}
Wind Speed: {current['wind_speed_10m']} km/h

Source: Open-Meteo
"""

        return weather_report

    except requests.RequestException as error:

        return f"Unable to fetch weather data: {error}"


if __name__ == "__main__":

    result = weather_agent("Munnar")

    print(result)
