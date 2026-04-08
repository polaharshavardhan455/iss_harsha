from datetime import datetime


def format_timestamp(unix_time):
    """Convert Unix timestamp to readable UTC time."""
    return datetime.utcfromtimestamp(unix_time).strftime("%Y-%m-%d %H:%M:%S UTC")


def display_iss_info(position, crew):
    """Print ISS position and crew info neatly to console."""

    print("=" * 50)
    print("             🛰️  ISS LIVE TRACKER")
    print("=" * 50)
    print(f"  📍 Latitude  : {position['latitude']}")
    print(f"  📍 Longitude : {position['longitude']}")
    print(f"  🕒 Time      : {format_timestamp(position['timestamp'])}")
    print("-" * 50)
    print(f"  👨‍🚀 People aboard ISS : {crew['count']}")
    for person in crew["astronauts"]:
        print(f"     - {person['name']} aboard {person['craft']}")
    print("=" * 50)