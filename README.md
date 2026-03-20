# ISS Live Tracker

Tracks the real-time position of the International Space Station.

## What it does
- Fetches live ISS coordinates from open-notify.org
- Displays latitude, longitude and UTC timestamp in the terminal
- Web app shows position on a map with nearest city/ocean via reverse geocoding
- Includes an ISS explainer section for first-time visitors
- Refreshes only on manual request (no auto-poll)

## How to run (terminal)
pip install -r requirements.txt
python main.py

## How to run (web app)
Just open index.html in any browser — no server needed for Phase 1.

## Files
- main.py         → terminal entry point, runs the update loop
- iss_tracker.py  → fetches ISS position from API
- utils.py        → formatting and display helpers
- index.html      → Phase 1 web application
- requirements.txt → Python dependencies

## Roadmap
- Phase 2: Flask backend — serve /api/iss so the web app doesn't need CORS proxies
- Phase 3: ISS pass predictor — when will ISS fly over your city?
- Phase 4: Orbital path — show next 30 min of predicted trajectory on the map# iss_harsha
