import requests

# Open-Meteo public API: no API key required.
url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 13.0827,
    "longitude": 80.2707,
    "current": "temperature_2m,relative_humidity_2m"
}

try:
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    current = data.get("current", {})
    print("Weather information for Chennai")
    print("Temperature:", current.get("temperature_2m"), "°C")
    print("Humidity:", current.get("relative_humidity_2m"), "%")

except requests.exceptions.Timeout:
    print("Request timed out. Try again.")
except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)
except requests.exceptions.RequestException as error:
    print("Network error:", error)
except ValueError:
    print("The server returned invalid JSON.")
