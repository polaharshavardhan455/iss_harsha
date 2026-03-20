from datetime import datetime

def format_timestamp(unix_time):
<<<<<<< HEAD
    """Convert Unix timestamp to readable UTC time."""

    return datetime.utcfromtimestamp(unix_time).strftime("%Y-%m-%d %H:%M:%S UTC")


def display_iss_info(position):
    """Print ISS position neatly to console."""

=======
    """Convert Unix timestamp to readable time."""
    
    return datetime.utcfromtimestamp(unix_time).strftime("%Y-%m-%d %H:%M:%S UTC")


def display_iss_info(position, crew):
    """Print ISS position and crew info neatly to console."""
    
>>>>>>> e50c5fb41f0f10e08513c4f46848a477f2686362
    print("=" * 45)
    print("          🛰️  ISS LIVE TRACKER")
    print("=" * 45)
    print(f"  📍 Latitude  : {position['latitude']}")
    print(f"  📍 Longitude : {position['longitude']}")
    print(f"  🕒 Time      : {format_timestamp(position['timestamp'])}")
<<<<<<< HEAD
=======
    print("-" * 45)
    print(f"  👨‍🚀 People in space : {crew['count']}")
    for person in crew["astronauts"]:
        print(f"     - {person['name']} aboard {person['craft']}")
>>>>>>> e50c5fb41f0f10e08513c4f46848a477f2686362
    print("=" * 45)