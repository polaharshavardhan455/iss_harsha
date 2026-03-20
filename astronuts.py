import requests

ASTROS_API_URL = "http://api.open-notify.org/astros.json"

def get_astronauts():
    """Fetch the astronauts currently in space."""

    response = requests.get(ASTROS_API_URL)
    data = response.json()

    astronauts = data["people"]   # list of {"name": "...", "craft": "..."}
    count = data["number"]        # total number of people in space

    return {
        "count": count,
        "astronauts": astronauts
    }

if __name__ == "__main__":
    result = get_astronauts()
    print(f"People in space right now: {result['count']}")
    for person in result["astronauts"]:
        print(f"  - {person['name']} aboard {person['craft']}")