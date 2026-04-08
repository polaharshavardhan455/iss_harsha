import time
from iss_tracker import get_iss_position
from astronuts import get_astronauts
from utils import display_iss_info


def main():
    print("🛰️  ISS Live Tracker started! Press Ctrl+C to stop.\n")

    while True:
        try:
            position = get_iss_position()
            crew     = get_astronauts()
            display_iss_info(position, crew)

            print("  🔄 Refreshing in 5 seconds...\n")
            time.sleep(5)

        except KeyboardInterrupt:
            print("\n👋 Tracker stopped. Goodbye!")
            break

        except Exception as e:
            print(f"❌ Error: {e}")
            time.sleep(5)


if __name__ == "__main__":
    main()