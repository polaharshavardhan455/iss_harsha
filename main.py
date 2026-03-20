import time
from iss_tracker import get_iss_position
<<<<<<< HEAD
=======
from astronuts import get_astronauts
>>>>>>> e50c5fb41f0f10e08513c4f46848a477f2686362
from utils import display_iss_info

def main():
    print("🛰️  ISS Live Tracker started! Press Ctrl+C to stop.\n")
<<<<<<< HEAD

    while True:
        try:
            position = get_iss_position()
            display_iss_info(position)

=======
    
    while True:
        try:
            position = get_iss_position()
            crew = get_astronauts()
            display_iss_info(position, crew)
            
>>>>>>> e50c5fb41f0f10e08513c4f46848a477f2686362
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