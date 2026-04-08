import requests

ISS_API_URL = "http://api.open-notify.org/iss-now.json"


def get_iss_position():
    """Fetch the current position of the ISS."""

    response = requests.get(ISS_API_URL)
    data = response.json()

    latitude  = data["iss_position"]["latitude"]
    longitude = data["iss_position"]["longitude"]
    timestamp = data["timestamp"]

    return {
        "latitude":  latitude,
        "longitude": longitude,
        "timestamp": timestamp,
    }


if __name__ == "__main__":
    position = get_iss_position()
    print(position)